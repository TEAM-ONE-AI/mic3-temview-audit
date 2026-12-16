"""One independent session for each model and retrieval condition."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import os
from pathlib import Path

from mic3.scientist.api import RATES, key
from mic3.validator.discover import investigate


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--paid", action="store_true", required=True)
    p.add_argument("--models", nargs="+", choices=RATES, default=list(RATES))
    p.add_argument("--arms", nargs="+", choices=["none","live"], default=["none","live"])
    p.add_argument("--directory", type=Path, default=Path("runs/open"))
    p.add_argument("--workers", type=int, choices=range(1,7), default=1)
    p.add_argument("--fix-confirmed", action="store_true", help="Run the independent gates and paid fixer after all six seals")
    args = p.parse_args()
    if args.fix_confirmed and (set(args.models)!=set(RATES) or set(args.arms)!={"live","none"}):
        p.error("Phase B requires a complete six-run matrix")
    key()
    if "live" in args.arms:
        key("VALENCY_TOKEN")
    jobs = [(args.directory/f"{model.split('-')[1]}-{arm}.json",model,arm)
            for model in args.models for arm in args.arms]
    if any(path.exists() for path,_,_ in jobs):
        raise SystemExit("Use a fresh directory")
    for env in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","NUMBA_NUM_THREADS","MKL_NUM_THREADS"):
        os.environ[env]="1"
    os.environ["CUDA_VISIBLE_DEVICES"]=""
    with ProcessPoolExecutor(args.workers) as pool:
        futures=[pool.submit(investigate,*job) for job in jobs]
        for future in futures:
            future.result()
    from mic3.validator.evaluate import advance, summarize
    rows = summarize(args.directory)
    if args.fix_confirmed:
        advance(args.directory, rows)
