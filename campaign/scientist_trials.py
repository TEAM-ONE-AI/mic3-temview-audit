"""Explicit paid entrypoint for paired trials. Do not silently rerun an existing transcript."""
import argparse
from pathlib import Path
from mic3.scientist.run import ARMS, investigate
from mic3.scientist.api import RATES
from mic3.scientist.recover import recover

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--paid", action="store_true", required=True)
    p.add_argument("--model", choices=RATES, required=True)
    p.add_argument("--seed", type=int, default=9137)
    p.add_argument("--directory", type=Path, default=Path("runs/scientist"))
    p.add_argument("--arms", nargs="+", choices=ARMS+["live","live-no-controls"],
                   default=["none","live","live-no-controls","static","search","no-controls"])
    args = p.parse_args()
    for arm in args.arms:
        path = args.directory / f"{args.model.split('-')[1]}-{args.seed}-{arm}.json"
        if not path.exists():
            investigate(path, args.model, "blind", arm, args.seed)
            recover(path)
