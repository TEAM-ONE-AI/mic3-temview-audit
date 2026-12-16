"""One matched TEM-view audit per model and retrieval condition."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from mic3.scientist.api import RATES, key
from mic3.scientist.run import investigate
from mic3.scientist.recover import recover
from mic3.scientist.replay import render


def compare(directory, models, arms, workers):
    key()
    if "live" in arms:
        key("VALENCY_TOKEN")
    jobs = []
    for model in models:
        for arm in arms:
            path = directory / f"{model.split('-')[1]}-audit-{arm}.json"
            if path.exists():
                raise FileExistsError(f"Choose a fresh output directory to avoid overwriting {path}")
            jobs.append((path, model, arm))
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = [pool.submit(investigate, path, model, "audit", arm, 0) for path, model, arm in jobs]
        for future in futures:
            future.result()
        list(pool.map(recover, (job[0] for job in jobs)))
    (directory / "REPORT.md").write_text(render(directory))


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--paid", action="store_true", required=True)
    p.add_argument("--models", nargs="+", choices=RATES, default=list(RATES))
    p.add_argument("--arms", nargs="+", choices=["none", "live", "static", "search"], default=["none", "live"])
    p.add_argument("--directory", type=Path, default=Path("runs/comparison"))
    p.add_argument("--workers", type=int, choices=range(1, 7), default=1)
    args = p.parse_args()
    compare(args.directory, args.models, args.arms, args.workers)
