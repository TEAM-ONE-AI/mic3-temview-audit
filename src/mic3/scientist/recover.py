"""A single, report-only fallback for exhausted decision budgets. Preserve all failed attempts."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path

from . import api
from .bench import digest, encode
from .run import record

REPORT_LIMIT = 12288


def final_prompt(run):
    records = [{"request": t["request"], "result": t["result"]} for t in run["turns"] if "error" not in t["result"]]
    return (run["header"] + "\nThe decision window has closed. No more tools or acquisitions. "
            "Return only the requested finish JSON in under 500 words. Use the successful observations below. "
            "Do not infer results from omitted experiments.\n" + encode(records))


def parse_report(text):
    # A complete finish object can be followed by a plain-language citation note.
    # Preserve the entire response in the receipt. No trailing content is actionable.
    report, end = json.JSONDecoder().raw_decode(text.strip())
    tail = text.strip()[end:].strip()
    if tail and not tail.startswith("Citation support:"):
        raise ValueError("Unexpected content after report")
    return report


def recover(path):
    run = json.loads(path.read_text())
    if "sha256" not in run or "recovery" in run or run["turns"][-1]["result"].get("finished"):
        return
    original = run.pop("sha256")
    if digest(run) != original:
        raise ValueError("Invalid trace")
    question = final_prompt(run)
    reply = api.ask(run["model"], question, max_output=REPORT_LIMIT)
    run["recovery"] = dict(initial_sha256=original, prompt_sha256=digest(question), reply=reply)
    run["sha256"] = digest(run)
    record(path, run)
    if parse_report(reply["text"])["action"] != "finish":
        raise RuntimeError("Not a report")
    print(path, "report recovered", flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--paid", action="store_true", required=True)
    p.add_argument("directory", type=Path)
    args = p.parse_args()
    with ThreadPoolExecutor(max_workers=5) as pool:
        list(pool.map(recover, args.directory.rglob("*.json")))
