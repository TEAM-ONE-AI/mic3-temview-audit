"""One-command native campaign. Credentials are only read by explicitly paid stages."""

import argparse
import os
import subprocess
import sys
from pathlib import Path

from mic3.validator.evaluate import summarize


def run(stage, *arguments):
    subprocess.run(
        [sys.executable, "-m", "mic3.validator." + stage, *arguments], check=True
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--paid", action="store_true", required=True)
    p.add_argument("--directory", type=Path, required=True)
    p.add_argument(
        "--repair",
        action="store_true",
        help="Give every model each independently accepted case",
    )
    args = p.parse_args()
    d = args.directory
    if d.exists():
        p.error("Use a new campaign directory")
    for name in (
        "OPENBLAS_NUM_THREADS",
        "OMP_NUM_THREADS",
        "MKL_NUM_THREADS",
        "NUMBA_NUM_THREADS",
    ):
        os.environ[name] = "1"
    os.environ["CUDA_VISIBLE_DEVICES"] = ""
    run("native", "--paid", "--directory", d)
    summarize(d)
    run("referee", "--paid", d)
    run("locks", d)
    if args.repair:
        run("repair", "--paid", d)
    run("audit_log", d)
