# PhysAudit · Can an AI scientist tell when its microscope is wrong?

**Fable 5.2 wrote a diffraction solver and found a missing silicon reflection.** At 20 nm its calculation predicted a 002/111 intensity ratio of 0.209. TEM-view exported 0.000143. An independent CPU abTEM calculation gave 0.231. A separate experimental patch recovered 0.213. This is the strongest of three new results from the open investigation.

[**Run the AI scientist**](NATIVE_AUDIT.md) · [Silicon diffraction](findings/07-silicon-double-diffraction/REPORT.md) · [Investigator reports](results/native/REPORT.md) · [Executed notebook](notebooks/reproduce.ipynb) · [Literature decisions](provenance/PROVENANCE.md)

![Silicon 002 reflection measured on three camera lengths against independent multislice](findings/07-silicon-double-diffraction/figure.png)

## Three investigators, one microscope

Sonnet 5.5, Opus 5.5 and Fable 5.2 received the official Challenge 4 brief, public instrument metadata and generic tools. They used native Claude Messages, high effort, prompt caching and live Valency MCP. Each could take 100 acquisitions over 40 rounds. Claude chose the experiments, wrote numerical analysis code and responded to measurements. Discovery had no source access or list of known defects.

![Investigators and matched repair trials](results/native/comparison.png)

An independent reviewer tested each reproducible report against alternative explanations. It rejected a thickness bias explained by EELS detector saturation and an apparent forbidden reflection consistent with the finite gold slab. Accepted reports needed a second failing measurement and a passing control. The reviewer supported seven of ten reports, covering five distinct issues. Source inspection narrowed the Ronchigram claim to a missing angular calibration. The earlier hint-assisted detector trial is excluded.

**Repair comparison incomplete.** Sonnet delivered three verified patches and Fable one. Opus returned refusals without tool calls. An Anthropic HTTP 403 interrupted the repair batches. Six sessions have partial records. No model ranking follows from those gaps. The new campaign cost **$14.19**, including review and incomplete attempts.

Use `make native-replay` to repeat the recorded analyses without credentials on Linux. [Methods, usage and limits](NATIVE_AUDIT.md) include a fresh paid run and independent patch verification. One run per model cannot establish a ranking.

## Earlier comparison with and without Valency

Claude independently rediscovered two TEM-view defects using **206 acquisitions across six open-ended investigations**. It wrote its own Python, tested physical predictions and submitted reproductions. Only after the evidence was locked did a separate Claude session see simulator source. The two generated patches each passed the relevant physical test and all 107 regression controls.

[**Run the open audit**](OPEN_AUDIT.md) · [Executed notebook](notebooks/reproduce.ipynb) · [Model reports](results/validator/REPORT.md) · [Valency evidence](provenance/PROVENANCE.md) · [Submission fixes](results/patch_validation.json)

![Comparison of independent investigators with and without Valency search](results/validator/comparison.png)

## From a failed prediction to a tested patch

[Opus with live Valency](results/validator/opus-live.json) observed a 16% discrepancy in focal spread. It registered a follow-up that isolated lens current, wrote the acquisition script and measured **2,793 Å against 2,400 Å predicted**. The abstract explained why chromatic aberration matters. The current coefficient came from the model’s derivation. A fresh session located the extra factor at `js/profile.js:51`. Its [one-line patch](results/validator/locks/01/candidate.patch) removed the discrepancy. Independent image fits also passed.

[Fable without search](results/validator/fable-none.json) showed why scientists need to withdraw claims. An EELS thickness slope of 0.651 looked wrong. After Fable reduced the current to avoid saturation, the slope recovered to 0.989, close to the predicted 1.

Each model had the official challenge brief, public instrument metadata, 18 turns and 50 acquisitions. No experiment menu or old findings entered the discovery prompt. **All six reports reproduced. Five metrics passed an independent physics control.** The sixth detected genuinely identical images with a statistic that also responded to specimen texture. Both arms found three supported core claims. One run per cell cannot establish a Valency advantage or rank the models. The [detector fixer](results/validator/locks/02/fix.json) initially failed the broader suite. A second session given the full six-mode requirements produced the [passing patch](results/validator/locks/02/expanded.patch).

The matrix cost **$10.69** in Claude tokens. Including the pilot and three correction sessions brings the open audit to **$12.51**. Run `make open-replay` on Linux to reproduce the recorded analyses without credentials. [Full methods, fresh paid runs and limitations](OPEN_AUDIT.md)

## Original physics investigation

The original campaign established **five discrepancies from 28 registered designs**. The first open comparison rediscovered 01 and 02. The high-effort campaign added 06–08. The [earlier guided model comparison](SCIENTIST.md) used a prepared menu based on those findings. Its results are separate from the open experiment.

## Audit scorecard

### Confirmed defects

Severity reflects the consequence for a user performing the measurement in the report. Each row links to a standalone replay, measured data, a figure and a proposed fix.

| Finding | What the measurement shows | Impact |
|---|---|---|
| [01 · Lens-current weighting](findings/01-lens-current/REPORT.md) | Matched 300 kV settings give 122.69 and 141.80 Å RMS. | **High · optics.** Graphene first-ring amplitude falls to 0.626 of reference. |
| [02 · Missing noise in six modes](findings/02-realistic-image-noise/REPORT.md) | TEM, HAADF-STEM, SAED, CBED, 4D-STEM and Ronchigram exports equal ideal arrays, including 6,553,600 raw cube values. | **High · counting statistics.** Finite dose gives zero frame noise. |
| [04 · Frozen exposures](findings/04-frozen-exposures/REPORT.md) | Off-axis holography and Lorentz TEM have plausible single-frame noise. All four repeated frames are identical. | **High · averaging.** Four-frame RMS stays at 100% instead of 50%. |
| [05 · 4D-STEM convergence](findings/05-4d-convergence/REPORT.md) | A 30 mrad command gives a 29.70 mrad disc while state reports the previous STEM value of 17 mrad. | **High · calibration.** An inverse-angle probe estimate would be 76% too large. |
| [07 · Silicon double diffraction](findings/07-silicon-double-diffraction/REPORT.md) | The 002/111 ratio at 20 nm is over 1,000× below both dynamical references. | **High · diffraction.** A student could infer a false extinction in a thick crystal. |
| [08 · ADF normalization](findings/08-haadf-normalization/REPORT.md) | A fourfold thickness change alters the matrix level by only 0.3%. | **High · quantification.** Arbitrary units lose their common scale between frames. |
| [06 · Ronchigram aperture](findings/06-ronchigram-aperture/REPORT.md) | A separate 45 mrad alignment aperture is absent from the exported calibration. | **Moderate · calibration.** The reported STEM semi-angle does not control this view. |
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

Run `make verify-patches` to export the pinned Git object into a temporary directory, let the official kit initialize it, run each script with `--check-fix`, test each [patch](patches) separately against its own assertion, then apply all eight together and repeat. Each physical assertion fails before and passes after. The [validation log](results/patch_validation.json) includes patch hashes and every retained control index. The test covers 107 passing points across ten sweeps, including the two single-frame noise controls that fail independence. It does not certify the entire simulator.

Patch 02 is an ideal unit-gain counting example. Its full-field and unity-collection assumptions need detector-specific calibration before quantitative use. Patch 03 labels the coherent array and leaves the scan physics intact. The vendor checkout remains untouched by the harness. [Issue drafts](issues/README.md) are ready for review and have not been filed.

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

- `make findings` runs each standalone script. For one report run `.venv/bin/python findings/01-lens-current/repro.py`. Add `--write` to update its figure and JSON. Standalone dependencies are NumPy, SciPy, the kit and Node.js, plus Matplotlib for writing figures. Finding 07 also needs ASE and abTEM for its CPU multislice reference. External checkouts can use TEMVIEW_ROOT and TEMVIEW_KIT (the directory containing temview_kit).
- `make multislice` reruns the CPU graphene propagation control, using a local request cache in runs/abtem_cache. [Results](results/audit/multislice.json) cover field and preset variation at fixed 0.1 Å pitch.
- `make test` runs the tests. `make eval` runs the synthetic benchmark and attempts local MLflow logging. For an offline run use `.venv/bin/python -m mic3.evals.run --no-mlflow --output runs/eval.json`.
- [Replay notebook](notebooks/reproduce.ipynb) runs the scripts, checks saved results, displays figures and runs the ablation without credentials. Use the project environment as the kernel or run `make notebook` to regenerate the saved outputs with nbclient.
- `.venv/bin/python -m mic3.audit.cli list` shows registrations. The CLI and stdio server (`python -m mic3.mcp_server`) share the same gate. No live literature service is needed to replay.
