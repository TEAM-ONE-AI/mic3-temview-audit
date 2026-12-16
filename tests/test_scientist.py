"""No network, paid inference, vendor, or API credentials required."""
import json
from pathlib import Path

import pytest

from mic3.scientist import api
from mic3.scientist.bench import digest
from mic3.scientist.blind import classical, fixtures, frames, score, standard_tests
from mic3.scientist.replay import grade, render, verify
from mic3.scientist.run import brief, prepare, prompt

ROOT = Path("results/scientist")


def test_offline_review_rebuilds_every_report(monkeypatch):
    def forbidden(*args, **kwargs):
        pytest.fail("No network during replay")

    monkeypatch.setattr(api, "ask", forbidden)
    monkeypatch.setattr("mic3.scientist.valency.live", forbidden)
    assert render(ROOT) == (ROOT/"REPORT.md").read_text()
    assert len(list(ROOT.rglob("*.json"))) == 33


def test_replay_checks_inner_records_even_with_new_outer_checksum():
    run = json.loads((ROOT/"sonnet-9137-none.json").read_text())
    run["turns"][0]["result"]["data"][0]["focus_A"] += 1
    del run["sha256"]
    run["sha256"] = digest(run)
    with pytest.raises(ValueError, match="Synthetic observations differ"):
        verify(run)


def test_disallowed_actions_and_overspend_are_rejected():
    proposal = {"action":"measure", "why":"test", "prediction":"one", "tests":[["A", 3],["C", 0]]}
    for change in ({"action":"read_file"}, {"action":"search"}, {"tests":[["A",4]]},
                   {"prediction":""}, {}):
        with pytest.raises(ValueError):
            prepare("blind", "none", proposal | change, [], 1)
    with pytest.raises(ValueError, match="Search Valency"):
        prepare("audit", "live", proposal, [], 20)
    assert prepare("blind", "none", proposal, [], 2)["cost"] == 2


def test_spending_reservations_fail_closed(tmp_path):
    path = tmp_path/"ledger.json"
    api.charge("request", api.LIMIT-1, path)
    with pytest.raises(RuntimeError):
        api.charge("new", 2, path)
    api.charge("request", 4, path)
    api.charge("new", 2, path)
    assert sum(json.loads(path.read_text()).values()) == 6


def test_blind_reference_calibration_and_alias():
    for seed in (9137, 45, 98):
        rows = frames(seed, standard_tests())
        reduced = frames(seed, standard_tests(), controls=False)
        assert reduced == [{k:v for k,v in r.items() if k != "pitch_A"} for r in rows]
        for r in rows:
            case = fixtures(seed)[r["device"]]
            assert .94 < r["var_mean"] < 1.06
            if "undersampled" in case:
                assert r["period_A"] == 4.8 and r["pitch_A"] == 1.6
            if not case and r["ppm"] == 1:
                assert r["focus_A"] == 50 and r["period_A"] == 2.4
        stats = score(seed, classical(rows))
        assert stats["exact"] == 6 and stats["restored"] == 4 and stats["fp"] == 0
    question = prompt(brief("blind","none"), [], 20)
    assert "9137" not in question and "fixtures" not in question
    assert "valency:" not in question and "results/" not in question


def test_matched_comparison_and_ledger_totals():
    totals = {"live":0, "none":0}
    cost = 0
    ids = set()
    for path in ROOT.rglob("*.json"):
        run = json.loads(path.read_text())
        stats = grade(run)
        cost += stats["micro_usd"]
        replies = [t["reply"] for t in run["turns"]]
        if "recovery" in run:
            replies.append(run["recovery"]["reply"])
        for r in replies:
            assert r["message_id"] not in ids
            ids.add(r["message_id"])
        if run["task"] == "audit":
            assert stats["acquisitions"] <= 20
            assert not stats["unmatched_citations"]
            totals[run["arm"]] += len(stats["symptoms"])
            assert any("papers" in t["result"] for t in run["turns"]) == (run["arm"] == "live")
    assert len(ids) == 176 and cost == 14_218_594
    assert totals == {"live":24, "none":22}


def test_controller_replays_blind_model_choices_without_api(tmp_path, monkeypatch):
    from mic3.scientist.run import investigate
    archived = json.loads((ROOT/"opus-9137-none.json").read_text())
    turns = iter(archived["turns"])
    out = tmp_path/"local.json"

    def replay_response(model, question):
        expected = next(turns)
        assert digest(question) == expected["prompt_sha256"]
        assert model == archived["model"]
        assert "test-secret" not in question
        return expected["reply"]

    monkeypatch.setenv("CLAUDE_API_KEY", "test-secret")
    monkeypatch.setattr(api, "ask", replay_response)
    investigate(out, archived["model"], "blind", "none", 9137)
    assert "test-secret" not in out.read_text()
    assert grade(json.loads(out.read_text())) == grade(archived)
