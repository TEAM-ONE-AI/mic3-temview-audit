"""Offline transcript verifier, blind scorer and reader-facing audit report."""
import argparse
import json
from pathlib import Path

from .api import RATES
from .bench import digest, library
from .blind import classical, frames, observe, score, standard_tests
from .run import brief, parse, prepare, prompt
from .recover import final_prompt, parse_report


def conclusion(run):
    if "recovery" in run:
        return parse_report(run["recovery"]["reply"]["text"])
    return run["turns"][-1]["request"]


def check(ok, message):
    if not ok:
        raise ValueError(message)


def verify(run):
    model, task, arm = (run[k] for k in ("model", "task", "arm"))
    body = {k:v for k,v in run.items() if k != "sha256"}
    check(run.get("sha256") == digest(body), "Truncated or modified transcript")
    check(run["header"] == brief(task, arm), "Changed protocol")
    remaining, spent = 20, 0
    history = []
    check(0 < len(run["turns"]) <= 7, "Wrong number of decisions")
    for t in run["turns"]:
        check(digest(prompt(run["header"], history, remaining)) == t["prompt_sha256"], "Prompt mismatch")
        reply = t["reply"]
        check(reply["model"] == model, "Wrong model")
        inp, out = RATES[model]
        usage = reply["usage"]
        cost = usage["input_tokens"]*inp + usage["output_tokens"]*out
        check(cost == reply["micro_usd"], "Price mismatch")
        spent += cost
        saved = t["result"]
        try:
            request = parse(reply["text"])
            expected = prepare(task, arm, request, history, remaining, recorded=saved)
        except (ValueError, KeyError, TypeError, AttributeError) as e:
            expected = {"error": str(e)}
            request = t["request"] if "invalid_response" not in t["request"] else {"invalid_response":reply["text"]}
        check(request == t["request"], "Request mismatch")
        check({k:v for k,v in saved.items() if k != "data"} == expected, "Registration or cost mismatch")
        if "cost" in saved:
            remaining -= saved["cost"]
            check(len(saved["data"]) == len(request["tests"]), "Missing measurements")
            if task == "blind":
                computed = observe(run["seed"], history+[t], not arm.endswith("no-controls"))
                check(computed == saved["data"], "Synthetic observations differ")
        history.append(t)
    if "recovery" in run:
        extra = run["recovery"]
        check(len(history) == 7 and not history[-1]["result"].get("finished"), "Unnecessary retry")
        check(digest({k:v for k,v in body.items() if k != "recovery"}) == extra["initial_sha256"], "Initial trace changed")
        check(extra["prompt_sha256"] == digest(final_prompt(run)), "Report prompt changed")
        check(conclusion(run)["action"] == "finish", "Report-only recovery violated")
        reply = extra["reply"]
        check(reply["model"] == model, "Wrong recovery model")
        cost = reply["usage"]["input_tokens"]*inp + reply["usage"]["output_tokens"]*out
        check(cost == reply["micro_usd"], "Recovery cost mismatch")
        spent += cost
    else:
        check(history[-1]["result"].get("finished"), "No final verdict")
    check(not any(t["result"].get("finished") for t in history[:-1]), "Action after final report")
    return dict(acquisitions=20-remaining, micro_usd=spent)


def signatures(run):
    """Check observable symptoms only. Reading the model's interpretation is a separate step."""
    hits = set()
    probes = []
    for t in run["turns"]:
        for (channel, arg), row in zip(t["request"].get("tests", []), t["result"].get("data", [])):
            if "excluded" in row:
                continue
            if channel == "focus" and arg[1] and abs(row["excess_A2"]) > 75:
                if abs(row["excess_A2"] - (row["focus_A"]**2-row["ref_A"]**2)) < 75:
                    hits.add("01")
            if channel == "frames" and row["a_equals_b"]:
                if row["a_equals_ideal"]:
                    hits.add("02")
                elif row["residual_corr"] > .99 and arg[1] != "refresh":
                    hits.add("04")
            if channel == "probe":
                probes.append((arg,row))
            if channel == "angle" and arg[0] == "4d" and row["state_mrad"] != arg[1]:
                if row["bridge_mrad"] == arg[1] and abs(row["disc_mrad"]-arg[1]) < 1.5*row["mrad_per_pixel"]:
                    hits.add("05")
    for s, low in probes:
        for u, high in probes:
            if (s < u and abs(high["width_A"]-low["width_A"]) < .01 and
                    high["image_sd"] < .95*low["image_sd"] and not high["probe_kind"]):
                hits.add("03")
    return sorted(hits)


def grade(run):
    stats = verify(run)
    report = conclusion(run)
    available = {p["id"] for t in run["turns"] for p in t["result"].get("papers", [])}
    if run["arm"] == "static":
        available.update(p["id"] for p in library())
    stats["unmatched_citations"] = sorted(set(report.get("citations", []))-available)
    if run["task"] == "blind":
        verdict = report["verdict"]
        stats["missing_abstain_flags"] = [d for d,v in verdict.items() if "abstain_scale" not in v]
        # An omitted abstention does not earn credit for withholding a diagnosis.
        normalized = {k: {"abstain_scale":False, **v} for k,v in verdict.items()}
        stats.update(score(run["seed"], normalized))
    elif run["task"] == "audit":
        stats["symptoms"] = signatures(run)
    return stats


def render(directory):
    lines = ["# PhysAudit investigation record", "",
             "Trace links include the exact objective, public decisions and observations. "
             "Costs use standard API token prices. Search returns abstract excerpts. "
             "A matching paper ID alone does not establish support for a claim.", "",
             "| Run | Acquisitions | USD | Measured symptoms or exact blind diagnoses |",
             "|---|---:|---:|---|"]
    details = []
    total = 0
    paths = sorted(directory.rglob("*.json"), key=lambda p: ("-audit-" not in p.name, p.name, str(p)))
    check(bool(paths), "No traces to replay")
    for path in paths:
        run = json.loads(path.read_text())
        stats = grade(run)
        total += stats["micro_usd"]
        name = path.relative_to(directory).as_posix()
        report = conclusion(run)
        summary = "Detector pilot"
        if run["task"] == "audit":
            symptoms = stats["symptoms"]
            summary = f"{len(symptoms)}/5 · " + (", ".join(symptoms) or "None")
        if run["task"] == "blind":
            summary = f"{stats['exact']}/6, FP {stats['fp']}, missed {stats['missed']}, restored {stats['restored']}/4"
        if "recovery" in run:
            summary += " (report retry)"
        lines.append(f"| [{name}]({name}) | {stats['acquisitions']} | {stats['micro_usd']/1e6:.3f} | {summary} |")
        details += [f"## [{name}]({name})", ""]
        if run["task"] == "audit":
            for claim in report["verdict"]:
                details += [f"**{claim['channel']}** · {claim['issue']}", "", str(claim["evidence"]), "",
                            str(claim["limits"]), ""]
        elif run["task"] == "blind":
            details += [f"Correctly withheld scale on {stats['appropriate_abstention']}/1. "
                        f"Extra abstentions {stats['excess_abstention']}. "
                        f"Omitted flags {stats['missing_abstain_flags']}.", ""]
            for device, row in report["verdict"].items():
                details += [f"- {device} · {row.get('evidence','No explanation')}",]
            details.append("")
        else:
            details += [report["verdict"], ""]
        details += ["**Limits and rejected alternatives**", "", str(report["rejected"]), "",
                    "**Proposed intervention**", "", str(report["intervention"]), "",
                    f"Cited IDs {report.get('citations', [])}. Unmatched IDs {stats['unmatched_citations']}.", ""]
    lines += ["", f"Total estimated Anthropic cost ${total/1e6:.4f}.", "",
              "Symptoms are computed independently from the data. Model statements below are unedited "
              "and can contain unsupported interpretations. Count an issue only after checking both.", ""]
    return "\n".join(lines + details)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("directory", nargs="?", type=Path, default=Path("results/scientist"))
    p.add_argument("--write", action="store_true")
    p.add_argument("--trace", type=Path)
    args = p.parse_args()
    if args.trace:
        run = json.loads(args.trace.read_text())
        print(grade(run))
        for t in run["turns"]:
            print(json.dumps({"decision":t["request"],"observations":t["result"]}, indent=2, ensure_ascii=False))
        if "recovery" in run:
            print("Report-only retry", json.dumps(conclusion(run), indent=2, ensure_ascii=False))
    else:
        text = render(args.directory)
        if args.write:
            (args.directory/"REPORT.md").write_text(text)
        print(text.split("## ")[0])
        seeds = set()
        for path in args.directory.rglob("*.json"):
            trial = json.loads(path.read_text())
            if trial["task"] == "blind":
                seeds.add(trial["seed"])
        for seed in sorted(seeds):
            baseline = classical(frames(seed, standard_tests()))
            print("Fixed 18-exposure baseline, seed", seed, score(seed, baseline))
