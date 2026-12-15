import json
from pathlib import Path

from mic3.audit.hypothesis import Registry


def test_archived_sweeps_match_registrations():
    reg = Registry()
    provenance = Path("provenance/provenance.jsonl").read_text()
    # Verify the archived bytes without recomputing large FFTs in a provenance test.
    sweeps = sorted((reg.root / "sweeps").glob("H-*/*-temview.json"))
    assert sweeps
    for path in sweeps:
        h = reg.load(path.parent.name)
        assert h.compute_hash() == h.content_hash
        assert f"[{h.id}]" in provenance
        sweep = json.loads(path.read_text())
        assert sweep["hypothesis_hash"] == h.content_hash
        assert sweep["started_at"] >= h.registered_at
        for point in sweep["points"]:
            assert point["predicted"] == h.predictions[point["index"]]
