"""Reissue recorded microscope actions without inference, credentials or live retrieval."""
import argparse
import json
from pathlib import Path

from mic3.instrument.client import Instrument
from mic3.scientist.auditor import measure
from mic3.scientist.replay import grade, signatures


def remeasure(path):
    run = json.loads(path.read_text())
    if run["task"] != "audit":
        raise ValueError("Choose a broad TEM-view audit trace")
    stats = grade(run)
    with Instrument() as inst:
        for t in run["turns"]:
            result = t["result"]
            if "cost" not in result:
                continue
            observed = []
            for test, setting in zip(t["request"]["tests"], result["settings"], strict=True):
                row = measure(inst, test, setting)
                observed.append(row)
                print(json.dumps({"test": test, "measurement":row}, allow_nan=False))
            result["data"] = observed
        if inst.n_acquisitions != stats["acquisitions"]:
            raise RuntimeError("Acquisition count differs from the original run")
    now = signatures(run)
    print("Acquisitions", stats["acquisitions"], "Recorded symptoms", stats["symptoms"], "Current symptoms", now)
    if now != stats["symptoms"]:
        raise SystemExit("Observed symptoms changed. Check the instrument revision and measured rows.")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("trace", type=Path, nargs="?", default=Path("results/scientist/sonnet-audit-live.json"))
    remeasure(p.parse_args().trace)
