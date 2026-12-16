"""Reissue the separate Si diffraction and ADF corrections against Fable and referee tests."""

from concurrent.futures import ProcessPoolExecutor
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory

from mic3.scientist.run import record
from mic3.validator.fix import export, test_edit
from mic3.validator.locks import authorize


def check(item):
    key, idx = item
    proof = authorize(Path("results/native"), key)
    with TemporaryDirectory() as work:
        root = Path(work) / "pin"
        export(root)
        patch = next(Path("patches").glob(idx + "-*.patch"))
        result = test_edit(root, patch.read_text(), proof)
        print(key, result.get("passed"), result.get("metric"), flush=True)
        return dict(
            case=key,
            patch=patch.name,
            sha256=sha256(patch.read_bytes()).hexdigest(),
            result=result,
        )


if __name__ == "__main__":
    with ProcessPoolExecutor(2) as pool:
        rows = list(pool.map(check, [("fable-43", "07"), ("fable-31", "08")]))
    if not all(row["result"].get("passed") for row in rows):
        raise SystemExit(
            "An independent correction failed. Preserve the earlier validation record."
        )
    record(Path("results/native/independent_patches.json"), rows)
