import copy
import json
from pathlib import Path

import pytest

from mic3.scientist import api
from mic3.validator import messages
from mic3.validator.locks import check_review
from mic3.validator.native import RULES
from mic3.validator.referee import eligible
from mic3.validator.replay import receipts
from mic3.validator.sandbox import execute

ROOT = Path("results/native")


def test_scientific_names_and_frozen_worker():
    code = "metric=ndimage.center_of_mass(np.eye(3))[0]; print(fft, optimize, signal, special, stats)"
    assert execute(code, None)["metric"] == 1
    assert "NameError" in execute(code, None, legacy_scope=True)["error"]


def test_native_cache_tariff_and_budget(tmp_path):
    usage = dict(
        input_tokens=100,
        output_tokens=200,
        cache_creation_input_tokens=300,
        cache_read_input_tokens=400,
    )
    assert [messages.price(m, usage) for m in api.RATES] == [2990, 5980, 11880]
    path = tmp_path / "spend.json"
    api.charge("one", 800, path, limit=900)
    with pytest.raises(RuntimeError):
        api.charge("two", 101, path, limit=900)
    api.charge("one", 50, path, limit=900)
    api.charge("two", 850, path, limit=900)
    assert sum(json.loads(path.read_text()).values()) == 900


def test_multi_turn_tool_results_and_cutoffs(monkeypatch):
    run = dict(
        model="claude-sonnet-5-5",
        settings=messages.SETTINGS,
        tools=[],
        instructions=RULES,
        rounds=3,
        remaining="10 acquisitions",
        receipts=[],
    )
    requests = []

    def mock(body):
        requests.append(copy.deepcopy(body))
        i = len(requests)
        return dict(
            model=run["model"],
            id=str(i),
            usage={},
            stop_reason="max_tokens" if i == 1 else "tool_use",
            content=[
                dict(type="tool_use", name="finish", input={"why": "test"}, id=str(i))
            ],
        ), 1

    monkeypatch.setattr(messages, "send", mock)
    calls = []

    def handle(req, i, uid):
        calls.append(i)
        run["finished"] = True
        return {"finished": True}

    messages.conversation(run, "go", handle, lambda: None)
    assert calls == [2]
    assert len(requests) == 2 and len(requests[1]["messages"]) == 3
    assert requests[1]["messages"][-1]["content"][0]["is_error"]
    assert requests[1]["output_config"] == {"effort": "high"}
    assert requests[1]["max_tokens"] == 16384
    assert (
        requests[1]["system"][0]["cache_control"]
        == requests[1]["cache_control"]
        == {"type": "ephemeral"}
    )


def test_pre_registration_and_tool_binding():
    run = json.loads((ROOT / "sonnet.json").read_text())
    assert receipts(run) > 0
    assert not any(
        x in run["instructions"]
        for x in ["profile.js", "lens-current weighting", "findings/"]
    )
    experiment = next(
        t for t in run["turns"] if t["request"]["action"] == "run_experiment"
    )
    experiment["request"]["code"] = "metric=123"
    with pytest.raises(ValueError, match="mismatch"):
        receipts(run)


def test_referee_requires_two_opposing_physical_tests():
    r = check_review(ROOT / "reviews/opus-33.json")
    assert eligible(r, r["decision"])
    assert not eligible(r, dict(r["decision"], control=r["decision"]["witness"]))
    assert not eligible(r, dict(r["decision"], control=0))
    assert not eligible(r, dict(r["decision"], witness=-1))
    r["tests"][r["decision"]["witness"] - 1]["result"]["calls"] = []
    assert not eligible(r, r["decision"])
    for case in ("sonnet-34", "opus-21"):
        r = check_review(ROOT / f"reviews/{case}.json")
        assert not eligible(r, r["decision"])
