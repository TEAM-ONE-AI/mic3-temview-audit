import json
from pathlib import Path

from mic3.audit.hypothesis import Registry


def test_archived_sweeps_match_registrations():
    reg = Registry()
    provenance = Path("provenance/provenance.jsonl").read_text()
    for entry in reg.list():
        h = reg.require(entry["id"])
        assert f"[{h.id}]" in provenance
        files = sorted((reg.root / "sweeps" / h.id).glob("*-temview.json"))
        assert files
        for path in files:
            sweep = json.loads(path.read_text())
            assert sweep["hypothesis_hash"] == h.content_hash
            assert sweep["started_at"] >= h.registered_at
            for point in sweep["points"]:
                assert point["predicted"] == h.predictions[point["index"]]
