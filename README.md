# PhysAudit · Can an AI scientist tell when its microscope is wrong?

**Five reproducible discrepancies, 28 registered hypotheses and 107 passing control measurements preserved after patching.** The most consequential optics error reduces graphene first-ring amplitude by 37% in a matched abTEM comparison. A second experiment shows why a realistic-looking noise pattern can still give the wrong answer when a student averages frames.

[Executed notebook](notebooks/reproduce.ipynb) · [Patch validation](results/patch_validation.json) · [Issue drafts](issues) · [Valency decision log](provenance/PROVENANCE.md) · [MCP replay](results/mcp_replay.json)

## What Claude decided

We gave Claude a virtual microscope, a menu of calibrated experiments and **20 acquisitions**. It chose settings, registered numerical predictions, saw the results and chose follow-ups. It had no access to the simulator source, our reports or the answer key. A local controller queried Valency MCP on Claude’s behalf. This is a retrospective test of independent diagnosis on TEM-view, using experiments designed during the original audit.

[**Read the experiment log**](results/scientist/REPORT.md) · [**Run your own auditor**](SCIENTIST.md) · [Sonnet’s live trace](results/scientist/sonnet-audit-live.json)

**One decision you can replay.** Sonnet measured 2,036 Å² excess focal variance at 200 kV and 7.5 ppm, against a prediction of zero. It dropped further lattice tests after three passes and increased the current fluctuation to 10 ppm. The excess rose to 3,616 Å², close to the 3,620 Å² expected by scaling its first observation quadratically. When it needed a definition of source broadening, it searched Valency again. It tested 0.4 and 2 Å source widths, then added 0.05 Å after the exported probe stayed fixed. [Literature and decision record](provenance/PROVENANCE.md#29-sonnet-55-live-audit-turn-3-does-the-stem-probe-definition-include-the-source-distribution)

### How many issues did each model report and substantiate?

Each cell shows two separate runs on the same TEM-view revision. Each run could identify up to five previously confirmed discrepancies.

| Model | Without search | Live Valency MCP | What differed |
|---|---:|---:|---|
| Sonnet 5.5 | 4, 3 | 4, 4 | Missed 02 in the second run without search |
| Opus 5.5 | 4, 4 | 4, 4 | Also suggested a fit bias once. We withheld it. |
| Fable 5.2 | 3, 4 | 4, 4 | Missed 02 in the first run without search |

Every run identified **01, 03 and 05**. Ten also found **02**. None established **04**. This gives 24 supported diagnoses with retrieval and 22 without, across six runs each. Two runs per condition cannot establish a retrieval advantage. Five broad runs needed a report-only retry after hitting the output limit. The record preserves failed calls and their cost. All 33 runs, including synthetic tests and pilots, cost an estimated **$14.22** in Claude tokens.

On six blind synthetic instruments all models and a fixed analytical baseline scored 6/6 with sampling metadata. Hiding pixel pitch reduced Sonnet and Opus to 4/6 with live retrieval. Both withheld two real calibration diagnoses. [Methods, limits and reproduction](SCIENTIST.md)

Run `make replay-scientist` to verify all transcripts offline. Run `make remeasure` to repeat Sonnet’s 20 acquisitions on TEM-view without model or literature credentials. Setup is under [Reproduce](#reproduce).

## Audit scorecard

### Confirmed defects

Severity reflects the consequence for a user performing the measurement in the report. Each row links to a standalone replay, measured data, a figure and a proposed fix.

| Finding | What the measurement shows | Impact |
|---|---|---|
| [01 · Lens-current weighting](findings/01-lens-current/REPORT.md) | Matched 300 kV settings give 122.69 and 141.80 Å RMS. | **High · optics.** Graphene first-ring amplitude falls to 0.626 of reference. |
| [02 · Missing noise in six modes](findings/02-realistic-image-noise/REPORT.md) | TEM, HAADF-STEM, SAED, CBED, 4D-STEM and Ronchigram exports equal ideal arrays, including 6,553,600 raw cube values. | **High · counting statistics.** Finite dose gives zero frame noise. |
| [04 · Frozen exposures](findings/04-frozen-exposures/REPORT.md) | Off-axis holography and Lorentz TEM have plausible single-frame noise. All four repeated frames are identical. | **High · averaging.** Four-frame RMS stays at 100% instead of 50%. |
| [05 · 4D-STEM convergence](findings/05-4d-convergence/REPORT.md) | A 30 mrad command gives a 29.70 mrad disc while state reports the previous STEM value of 17 mrad. | **High · calibration.** An inverse-angle probe estimate would be 76% too large. |
| [03 · Coherent probe label](findings/03-stem-probe-readout/REPORT.md) | The probe stays at 0.522 Å while silicon scan contrast falls 40%. | **Moderate · interpretation.** The coherent array understates the modelled effective width by 2.60 Å at 3 Å source FWHM. |

![Matched acquisitions and the abTEM propagation control](findings/01-lens-current/figure.png)

### Verified within the tested settings

| Test | Result and limit of inference |
|---|---|
| Thon minima | 18/18 uncorrected and 22/23 corrected points passed. One corrected miss remains unresolved. |
| Scherzer readback | 9/9 corrected and 9/9 uncorrected settings agree with the extended convention within 0.06 nm. A second design removed the invalid corrector-only override. |
| Spatial coherence | 18/18 pass at 80, 200 and 300 kV, ±30 nm defocus and 0.5–1.5 mrad illumination. Maximum relative discrepancy in squared semi-angle difference is 0.56%. |
| Energy and high-voltage terms | All six zero-current settings pass for both RMS focal spread and information limit. |
| Graphene SAED | 8/8 measurable patterns recover the reciprocal scale within 1%. One pattern had no match. |
| 4D pupil and STEM state | All seven adequately sampled discs pass. The conventional STEM state tracks 4/4 commands. |
| Spectroscopy | EELS and EDS variance–mean slopes are 1.025 and 1.073. Both change across repeated acquisitions. These are counting checks only. |
| Holography and Lorentz TEM | Single-frame slopes of 0.998 and 1.029 agree with signal-dependent variance. [The temporal test fails](findings/04-frozen-exposures/REPORT.md). |

![Ten modes checked against ideal and repeat acquisitions](findings/02-realistic-image-noise/figure.png)

### Screened out or inconclusive

| Candidate | Why it was withheld |
|---|---|
| Au, Si and SrTiO₃ camera errors | Nearest-shell matching can select diffuse peaks near 0.124 Å⁻¹. At 80 kV and 1500 mm the Au axial half-field is 0.351 Å⁻¹, below the first allowed bulk shell at 0.425 Å⁻¹. Silicon extinctions also complicate indexing. |
| 4D bright-field outlier | The 10 mrad radius at 80 kV is only 2.76 pixels. The 200 kV equivalent also misses the five-pixel cutoff. Both were removed from the physical interpretation. |
| Ronchigram flat radius | All nine texture thresholds miss the quarter-wave prediction. Texture depends on the specimen and lacks an independent angular calibration here. This does not establish a phase error. |
| MTF or DQE from ideal exports | A zero noise spectrum makes high/low power ratios undefined. The counting control in 02 illustrates scale only. |
| Untested physics | HAADF elemental scaling, dynamical and temperature-dependent intensities, EELS plural scattering, EDS linewidths and beam damage still need directly relevant literature priors and dedicated experiments. |

[All frozen designs](results/audit/hypotheses) and [raw sweep summaries](results/audit/sweeps) include failed fits and exclusions. The 28 registrations use 14 distinct observables and nine distinct archived literature records. Multiple designs reuse the same passage. The second campaign was registered after the first three findings were localized. New source inspection was restricted to confirmed discrepancies after the second evidence lock.

## Original investigation and MCP protocol

The original Claude-led investigation used Valency MCP to select physical priors. The [local MCP server](src/mic3/mcp_server.py) lets a client inspect, register and measure hypotheses. **Run `make replay-mcp` to replay the tool protocol without a model key.** It starts a real stdio client and server in a temporary registry. It reuses the saved design. No model is asked to regenerate the hypothesis, and no new literature query is sent.

1. The archived Hu & Tanaka passage identifies energy, voltage and current instability as resolution limits. The lens equation supplies the coefficients.
2. The [matched design](campaign/specs/optics_h01_lens_current_differential.json) trades current against high voltage at fixed predicted focal variance.
3. The server rejects a premature sweep with `GATE_REFUSED`.
4. Registration freezes predictions, units, a 75 Å² tolerance and sampling controls under design ID `H-lens-current-focal-spread-term-c-4235ed23`.
5. The [trace](results/mcp_replay.json) includes the original and new SHA-256 digests. Each covers its registration time.
6. The replay acquires two extremes and an identical-settings control using the public kit.
7. The fitted range stays below 0.569 Å⁻¹ against 1.12 Å⁻¹ Nyquist. Excess variances are 374, 5223 and 0 Å².
8. The [separate abTEM check](campaign/check_multislice.py) supplies independently matched 1/e widths and verifies the loss of contrast.
9. Only after black-box verification does source inspection locate the extra factor in `focalSpread`.
10. The [patch harness](campaign/verify_patches.py) repeats the physical assertions in a fresh archive of the pin.

## Tested patches

Run `make verify-patches` to export the pinned Git object into a temporary directory, let the official kit initialize it, run each script with `--check-fix`, test each [patch](patches) separately against its own assertion, then apply all five together and repeat. Each physical assertion fails before and passes after. The [validation log](results/patch_validation.json) includes patch hashes and every retained control index. The test covers 107 passing points across ten sweeps, including the two single-frame noise controls that fail independence. It does not certify the entire simulator.

Patch 02 is an ideal unit-gain counting example. Its full-field and unity-collection assumptions need detector-specific calibration before quantitative use. Patch 03 labels the coherent array and leaves the scan physics intact. The vendor checkout remains untouched by the harness. Issue drafts are ready for review and have not been filed.

## Paired synthetic benchmark

![Detection and false positives by strategy](results/eval.png)

Twelve paired object seeds, seven single-bug twins, one clean twin and four tests per strategy. The grounded strategy caught 80/84 targeted injections with 0/48 false flags. Removing sampling controls caught 82/84 with 6/48 false flags. The error bars are 1.96 standard errors of seed means. Zero observed variation does not imply zero population uncertainty. The blind arms bypass the gate by design. This comparison evaluates written strategies and cannot isolate a causal effect of Valency retrieval or rank language models. [Per-seed results](results/eval_summary.json)

## Reproduce

Use Python 3.13, Node.js 20+, Git, Make and uv. Start from the repository root. Skip the clone commands if the pinned vendor checkouts are already present. The kit automatically applies its scripted-damage timing patch on first connection. Use a writable, dedicated checkout. The audit was replayed from a clean pin with this standard kit behavior.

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
- [Replay notebook](notebooks/reproduce.ipynb) runs the scripts, checks saved results, displays figures and runs the ablation without credentials. Use the project environment as the kernel or run `make notebook` to regenerate the saved outputs with nbclient.
- `.venv/bin/python -m mic3.audit.cli list` shows registrations. The CLI and stdio server (`python -m mic3.mcp_server`) share the same gate. No live literature service is needed to replay.
