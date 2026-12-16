"""Trusted check process for one isolated code revision. No credentials in its environment."""
import json
from pathlib import Path
import sys
import tempfile

from mic3.validator.gate import replay_metric
from verify_patches import controls, replay, PATCHES

if __name__=="__main__":
    proof=json.loads(sys.stdin.read())
    measured=replay_metric(proof["finding"]["repro_code"])
    passed=abs(measured["metric"])<=proof["tolerance"]
    result=dict(metric=measured["metric"],within_tolerance=passed)
    if passed:
        patch=next(p for p in PATCHES if p.name.startswith(proof["issue"]+"-"))
        result["independent"]=replay(True,[patch])[patch.stem]
        with tempfile.TemporaryDirectory() as work:
            result["controls"]=controls(Path(work))
    print(json.dumps(result,allow_nan=False))
