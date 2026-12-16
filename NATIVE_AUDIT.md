# The high-effort microscope audit

[Investigator reports](results/native/REPORT.md) · [Adjudication](results/native/adjudication.json) · [Reproduction notebook](notebooks/reproduce.ipynb) · [Earlier search ablation](OPEN_AUDIT.md)

## Results

All three investigators measured all six domains. Of 35 registrations and 295 acquisitions, ten submissions repeated on a fresh instrument. Seven survived a separate review with 61 further programs and 128 acquisitions. Seven reports represent five distinct supported issues. The labels below count the narrowest justified claim. The three rejected reports are a fraction of submitted claims, not a population false-positive rate.

| Investigator | Supported findings | Rejected | Rounds | Acquisitions per issue | Discovery USD per issue | Total USD per issue |
|---|---|---:|---:|---:|---:|---:|
| [Sonnet 5.5](results/native/sonnet.json) | 01, 02 | 1 | 28 | 49.5 | 0.23 | 0.79 |
| [Opus 5.5](results/native/opus.json) | 02, 06 | 1 | 36 | 48.5 | 0.92 | 1.21 |
| [Fable 5.2](results/native/fable.json) | 02, 07, 08 | 1 | 13 | 33.0 | 2.15 | 3.40 |

**Three new results.** Fable wrote a Bloch-wave solver that predicted a strong [Si 002 reflection](findings/07-silicon-double-diffraction/REPORT.md). An independent CPU abTEM check supported the multi-order discrepancy. Fable also demonstrated [loss of scale between HAADF frames](findings/08-haadf-normalization/REPORT.md). The reviewer checked that contrast within a frame still carries thickness information. Opus found [missing Ronchigram calibration](findings/06-ronchigram-aperture/REPORT.md). Sonnet's source review established that the alignment aperture is separate by design. Only the metadata concern survives. The independent fix preserves the optical behaviour.

**One revealing disagreement.** Fable correctly observed that the probe array stays coherent. The [reviewer](results/native/reviews/fable-42.json) rejected the premise that the array itself must incorporate source broadening. We retain finding 03 as a labelling concern. The score does not credit a defective probe equation. Fable first exceeded the output cap in one response despite the larger budget and later submitted the probe at mismatched settings. The failed calls and eventual matching reproduction are all archived.

### Repair comparison

The five common cases use one accepted reproduction per distinct issue, selecting the shorter Opus TEM repro for 02. Each cell started independently. A dash in the chart means that no verified model patch is available. The [scorecard](results/native/scorecard.json) and [post-run classifications](results/native/adjudication.json) retain the reasons.

| Locked case | Sonnet | Opus | Fable |
|---|---|---|---|
| 01 · current | [Passed](results/native/locks/sonnet-37/sonnet.patch) | Refusal | [Passed](results/native/locks/sonnet-37/fable.patch) |
| 02 · TEM noise | [Passed](results/native/locks/opus-39/sonnet.patch) | Refusal | Interrupted |
| 06 · alignment aperture | [Declined on scientific grounds](results/native/locks/opus-33/sonnet.json) | Refusal | Interrupted |
| 07 · silicon | Interrupted | Refusal | Interrupted |
| 08 · HAADF | [Passed](results/native/locks/fable-31/sonnet.patch) | Refusal | Interrupted |

Each successful patch passed the submitted repro, a separate witness, a null and 107 archived positives. A successful TEM fix here is not evidence that all six exports were corrected. The eight submission patches under `patches/` are separate from this model score. The independent patches for 07 and 08 also passed the unchanged model measurements, reviewer tests and 107 controls in isolation. [Evidence](results/native/independent_patches.json) can be regenerated with `.venv/bin/python campaign/check_independent_patches.py`.

Both worker pools reported an Anthropic HTTP 403 for Fable 5.2, with a temporary organization suspension until 14:42:06 UTC on December 16, 2026. Only the first error per pool was exposed. Six partial sessions were sealed as interrupted. All five Opus sessions returned refusal stops without source calls, including one interrupted session. The original controller continued after empty responses. It now terminates on the first refusal. No paid recovery trials were run. These outcomes do not measure comparative repair skill.

The campaign used 272 billed Messages responses and 4,730,757 cached input tokens. Estimated discovery cost was $8.76, independent review $2.55 and attempted repair $2.87, for $14.19 in total before rounding components. No new no-search arm was run. Raw investigator conclusions can be wrong and are preserved as submitted.

## Reproduce the experiment

Follow the [pinned setup](README.md#reproduce). The launchers use Linux with libseccomp, Python 3.13 and Node 24. From the repository root, no credentials are needed for the following commands.

```bash
.venv/bin/python -m mic3.validator.audit_log
make native-replay
make native-score
make native-patches
```

The first command checks the recorded messages, tool arguments, hashes, citations, budgets, scientific gates and patch receipts. Replay executes the saved Python in isolated workers with archived instrument responses. The score command redraws the figure using the post-run classifications. The last command requires the vendor checkouts. It remeasures each locked discrepancy and checks every successful model patch independently on a temporary export. Allow several minutes for the 107 controls per patch.

### Fresh investigations with your own credentials

Set `CLAUDE_API_KEY` and `VALENCY_TOKEN` in a private, ignored `.env` file, one `NAME=value` per line. The following command incurs API charges. Use an empty destination that does not yet exist.

```bash
.venv/bin/python campaign/high_effort.py --paid --directory runs/my-audit --repair
```

Omit `--repair` to stop before any source access. The workflow launches three independent investigators, writes `REPORT.md`, obtains a fresh black-box review per reproduced claim, freezes eligible evidence and optionally runs all three repair models on every accepted case. The summary distinguishes submitted reports, decisions and tested corrections. For a single discovery session use the following command.

```bash
.venv/bin/python -m mic3.validator.native --paid --directory runs/single --models claude-sonnet-5-5
```

The matrix gate requires all three investigators. Individual stages are also callable with `python -m mic3.validator.referee --paid DIR`, `python -m mic3.validator.locks DIR` and `python -m mic3.validator.repair --paid DIR --cases CASE ...`. The latter accepts sealed case keys such as `opus-33`, where the number is the tool record index, starting at one. Summaries and classifications for the archived comparison apply only to its traces. Redrawing the chart uses the recorded classifications. New campaign labels require scientific adjudication.

## What was held constant

- All investigators saw the official Challenge 4 README, the same public manual and starting state, six generic [tool definitions](src/mic3/validator/native.py) and the same instruction to keep investigating across domains. No defect catalogue, earlier observations, equations, numerical thresholds or source files were supplied by the harness. The challenge itself names several scientific targets.
- Claude Messages used adaptive thinking, explicit `output_config.effort=high`, 16,384 maximum output tokens per response, up to 40 model rounds, 100 acquisitions including submissions, 12 live Valency lookups and two optional quick CPU abTEM references. Equal API effort settings do not guarantee equal reasoning-token counts. One response can contain multiple tool calls.
- The [client](src/mic3/validator/messages.py) caches the system prefix and growing conversation. It preserves tool IDs and returns native tool results. The controller discards calls from truncated replies and charges their tokens. The saved trace includes public tool reasoning, code, outputs, usage and request digests. Private thinking blocks remain in memory. Offline replay verifies measured actions. It cannot regenerate hidden provider state or guarantee identical fresh API outputs.
- The local ledger `runs/native-spend.json` reserves each request against a separate $50 campaign limit, using a conservative byte estimate and the full output allowance. Timeout reservations remain charged. This is a local limit, not a billing guarantee for the account. The rates follow [Anthropic standard pricing](https://platform.claude.com/docs/en/about-claude/pricing), including five-minute cache writes and reads. Each receipt rounds up to the nearest microdollar. Costs estimate Claude usage only.

## Why a repeatable anomaly can still be wrong

1. **Discovery.** An investigator supplies its own prediction, physical units, tolerance and sampling controls. The controller persists a hash before the first acquisition, even for an immediate experiment attached to registration. Fresh workers have NumPy, SciPy and the six named SciPy modules. They have no direct filesystem or network access after startup. Only the broker owns the instrument and acquisition allowance.
2. **Replication.** A submission must measure an out-of-tolerance discrepancy that agrees in sign and magnitude with a preceding experiment under the same registration. An invalid request or an error is retained and earns no credit.
3. **Independent challenge.** A new Opus 5.5 [reviewer](src/mic3/validator/referee.py) receives the claim, measurement, manual and cited passages. It gets up to eight rounds and 32 acquisitions. It must supply a second quantitative test and a null control, with predictions recorded before measurement. It can reject the interpretation or abstain. Using Opus for every review keeps the reviewer constant, with possible shared-model bias.
4. **Source gate.** The [gate](src/mic3/validator/locks.py) checks all three campaign seals and the review, repeats the submitted program, repeats the independent discrepancy and verifies the control still passes. Each case gets its own standalone Python reproduction and SHA-256 lock. No issue number or domain-specific correction unlocks the gate. The code checks consistency. A scientist still needs to judge whether the test is relevant.
5. **Repair.** Each [fixer](src/mic3/validator/repair.py) starts a separate conversation with the same submitted evidence. It has 16 model rounds, at most three patch attempts, read-only JS search and access to a disposable pinned copy. All three models use the same brief. There is no expanded hint session. An accepted edit must bring the original metric and independent witness within tolerance, preserve the null and pass all 107 archived regression points. Trials are independent. Passing these tests establishes the tested scope only.

## Two useful rejections

- [Sonnet's EELS submission](results/native/reviews/sonnet-34.json) measured a real thickness bias. Six saturated channels clipped the zero-loss peak. The reviewer varied exposure and current, recovered the log-ratio trend and showed why the exported saturation warning mattered. We count this as an unsupported physics defect.
- [Opus's gold diffraction submission](results/native/reviews/opus-21.json) treated the extinction rule for an infinite fcc crystal as exact for a finite slab. One uncompensated outer plane can produce a weak 110 reflection. The measured absolute intensity changed little while the allowed 200 peak grew with thickness. That observation does not establish a layer-construction error.

## What the literature did

The [decision log](provenance/PROVENANCE.md) links registrations to returned records and distinguishes model predictions from quoted passages. A valid identifier proves retrieval, not relevance. Sonnet reused optical papers for detector and spectroscopy hypotheses. Those citations do not establish its counting or thickness equations. Opus retrieved a paper on focus pairs in Ronchigrams. Its aperture hypothesis followed an earlier unexpected observation. The independent physical test uses focus pairs to check the display-scale explanation. The paper does not supply the aperture error or its magnitude. This campaign used live search in every cell. It cannot estimate a retrieval advantage.
