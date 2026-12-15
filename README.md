# 3.9 Literature-Grounded TEM-view Physics Audit (`temview-audit`)

Machine Learning for Microscopy Hackathon 3 (Dec 15–17, 2026) — Challenge 4 *physics audit* of the
[TEM-view](https://github.com/Advanced-EM/TEM-view) digital twin (pinned commit in `data/vendor/TEM-view-hackathon-2026/TEMVIEW_COMMIT`).

## Results

The audit retained **three findings from 17 registered hypotheses**. Each report includes a kit example, a standalone replay, measured data, a figure and a proposed source change. Suggested fixes are documented only.

| Finding | Evidence | Consequence |
|---|---|---|
| [01 · Lens-current weighting](findings/01-lens-current/REPORT.md) | Matched 300 kV settings give 122.69 and 141.80 Å RMS. | The exported spread reduces graphene first-ring amplitude by about 37% in the abTEM control. |
| [02 · Realistic acquisition](findings/02-realistic-image-noise/REPORT.md) | Gold TEM and HAADF-STEM pairs are identical from 10 to 1000 e⁻/Å². | Noise visible in the renderer is missing from kit image arrays. |
| [03 · Probe readout](findings/03-stem-probe-readout/REPORT.md) | The probe stays at 0.522 Å while the source changes from 0.05 to 3 Å and the image responds. | The unlabelled coherent array can understate effective width by 2.60 Å under a Gaussian source model. |

The [17 provenance entries](provenance/provenance.jsonl) record the Valency passages used to motivate the [frozen designs](results/audit/hypotheses). Papers can identify the relevant variables without specifying every coefficient. Reports separate these priors from analytic derivations and numerical controls. The [sweeps](results/audit/sweeps) include rejected candidates.

**Screening decisions.** The SAED nearest-shell estimator sometimes selects diffuse peaks near 0.124 Å⁻¹ when the expected spots leave the detector. For example, at 80 kV and 1500 mm the Au axial half-field is 0.351 Å⁻¹, below even the first allowed bulk shell at 0.425 Å⁻¹. Silicon also permits dynamical intensity at kinematically forbidden positions. These screens do not establish camera error. The Thon tests passed 18/18 and 22/23 valid points. A single miss and unavailable Scherzer readings do not establish a separate defect. Zero detector residuals cannot support an MTF estimate. Spectroscopy has synthetic recovery tests and detector controls only.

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

The ± values are descriptive normal-approximation half-widths over just three seeds. Detection is targeted to each injected bug. False positives are per hypothesis on the bug-free twin. This synthetic comparison evaluates complete strategies and cannot isolate a causal effect of literature retrieval alone. See [per-seed results](results/eval_summary.json).

## Reproduce

Use Python 3.13, Node.js, Git, Make and uv. Start from the repository root. Skip the clone commands if the pinned vendor checkouts are already present. The kit automatically applies its scripted-damage timing patch on first connection. Use a writable, dedicated checkout. The audit was replayed from a clean pin with this standard kit behavior.

```bash
mkdir -p data/vendor
git clone https://github.com/Advanced-EM/TEM-view.git data/vendor/TEM-view
git -C data/vendor/TEM-view checkout 54f8bba11a448ea0872020695580ede2923d27b8
git clone https://github.com/Advanced-EM/TEM-view-hackathon-2026.git data/vendor/TEM-view-hackathon-2026
git -C data/vendor/TEM-view-hackathon-2026 checkout 8cc3755640e0c2b881a4c56113390a2a989ed2cc
uv sync --extra dev
make verify
```

- `make findings` runs each standalone script. For one report run `.venv/bin/python findings/01-lens-current/repro.py`. Add `--write` to update its figure and JSON. Standalone dependencies are NumPy, SciPy, the kit and Node.js, plus Matplotlib for writing figures. External checkouts can use TEMVIEW_ROOT and TEMVIEW_KIT (the directory containing temview_kit).
- `make multislice` reruns the CPU graphene propagation control, using a local request cache in runs/abtem_cache. [Results](results/audit/multislice.json) cover field and preset variation at fixed 0.1 Å pitch.
- `make test` runs the tests. `make eval` runs the synthetic benchmark and attempts local MLflow logging. For an offline run use `.venv/bin/python -m mic3.evals.run --no-mlflow --output runs/eval.json`.
- [Replay notebook](notebooks/reproduce.ipynb) runs the scripts, checks saved results, displays figures and runs the ablation without credentials. Use the project environment as the kernel.
- `.venv/bin/python -m mic3.audit.cli list` shows registrations. The CLI and stdio server (`python -m mic3.mcp_server`) share the same gate. No live literature service is needed to replay.
