# 3.9 Literature-Grounded TEM-view Physics Audit (`temview-audit`)

Machine Learning for Microscopy Hackathon 3 (Dec 15–17, 2026) — Challenge 4 *physics audit* of the
[TEM-view](https://github.com/Advanced-EM/TEM-view) digital twin (pinned commit in `data/vendor/TEM-view-hackathon-2026/TEMVIEW_COMMIT`).

An autonomous, literature-grounded agent for validating scientific instruments: it may only run an experiment on
the virtual microscope after pre-registering a falsifiable hypothesis that cites a paper retrieved through the
**Valency MCP**, names the observable and its physical unit, freezes a numerical prediction and tolerance, and
declares convention and sampling controls. Findings are written in the challenge's `REPORT_TEMPLATE.md` format with
a standalone `temview_kit` repro script and a theory-vs-TEM-view(-vs-abTEM) figure.

## Architecture (`src/mic3/`)

```
Valency MCP ──► register_hypothesis ──► [GATE: citation+passage+equation+unit+frozen prediction
 (literature)        (MCP / CLI)          +tolerance+convention & Nyquist/FOV controls, sha256]
                                                 │
            run_audit_sweep ◄────────────────────┘          run_abtem_oracle (dynamical multislice)
                  │                                                │
   instrument/client.py (temview_kit public API only)     instrument/abtem_oracle.py
                  │                                                │
                  └──► instrument/observables.py + audit/measures.py (black-box extractors, units, k_feature)
                                       │
                  audit/runner.py: per-point theory vs measurement, automatic Nyquist/FOV exclusion, verdict
                                       │
                  audit/report.py: findings/NN-slug/{REPORT.md, repro.py, figure.png, data.json}
```

| Module | Role |
|---|---|
| `physics.py` | Independent analytic theory (CTF, envelopes, probe, Ronchigram, Debye–Waller, EELS/EDS) with every convention explicit (rms vs 1/e focal spread, 1/e semi-angle, FWHM energy spread, relativistic factors). |
| `instrument/` | Vendor-path resolution (labcl, worktrees, Colab), deterministic `Instrument` (state leaks between acquisitions removed), abTEM oracle with cache, pure-NumPy extractors, `SyntheticTEM` analytic twin with injectable bugs. |
| `audit/` | Hypothesis schema + immutable registry + gate, safe prediction-expression evaluator, measure registry (plugins `measures_<domain>.py`), sweep runner, report emitter, CLI. |
| `mcp_server.py` | stdio MCP server (`mcp` 2.x): `inspect_instrument`, `register_hypothesis`, `run_audit_sweep`, `run_abtem_oracle`, `emit_finding_report`, `log_literature`. |
| `evals/` | `make eval`: grounded planner vs ablation vs un-grounded sweepers on injected-bug twins; MLflow logging. |

## Scientific-integrity protocol
* **Stage A (discovery) is black-box:** TEM-view is touched only through `temview_kit` public methods and
  `temview_abtem`; simulator sources (`TEM-view/js/`, `tools/temview-py` internals) are not read. Stage B (source
  inspection, for `## Suggested fix` only) happens after a finding is reproduced, controlled and independently reviewed.
* **Pre-registration:** `results/audit/hypotheses/*.json` are immutable and hashed; sweeps record the hash; revised
  designs are new hypotheses (`(v2)`), so the full decision trail stays visible. Every registration appends to
  `provenance/provenance.jsonl`.
* **Artifact controls:** points probing above 0.8×Nyquist or too few cycles per field of view are *excluded*, not
  counted as defects; thresholds come from known-answer validation of each extractor on the analytic twin.

## Eval (`make eval`, 3 object seeds, 8 twins: 1 bug-free + 7 single-bug)

| arm | gate-valid hypotheses | bug detection | false-positive rate (bug-free twin) |
|---|---|---|---|
| Valency-grounded planner + controls | 1.00 | 0.95 ± 0.09 | **0.00** |
| ablation: grounded, no sampling controls | 1.00 | 1.00 | 0.08 ± 0.16 |
| un-grounded sweeper (memory formulas) | 0.00 | 1.00 | 1.00 |
| un-grounded, self-calibrated on data | 0.00 | 0.57 | 0.50 |

## Quickstart (labcl / laptop / Colab)
```bash
uv venv && uv pip install -e '.[dev]'             # or: pip install -r requirements.txt && pip install -e .
ln -s /path/to/vendor data/vendor                  # TEM-view (pinned) + TEM-view-hackathon-2026
.venv/bin/pytest -q
python -m mic3.audit.cli register campaign/specs/h01_temporal_envelope.json
python -m mic3.audit.cli sweep <hypothesis_id>
python -m mic3.evals.run                           # make eval
python -m mic3.mcp_server                          # stdio MCP server (see .mcp.json.example)
```
Findings: `findings/`. Reproduction notebook: `notebooks/reproduce.ipynb`.
