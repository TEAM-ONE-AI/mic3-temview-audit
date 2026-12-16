# Running PhysAudit on TEM-view

The comparison asks whether a model can diagnose an instrument when it controls a limited number of experiments. The prompts expose five measurement channels and the available settings. They include the matched magnetic-lens design, units and several tolerances. The model decides what to try, what to predict and how to interpret the results. It cannot execute code, read files or inspect past answers. These trials test experiment selection and interpretation within a prepared instrument adapter. They do not measure unrestricted discovery or generalization to arbitrary software.

## Review without paying

Follow the [environment setup](README.md#reproduce) from the repository root. For transcript verification alone, the Python environment suffices. The two vendor checkouts are needed to reacquire images.

```bash
make replay-scientist
.venv/bin/python -m mic3.scientist.replay --trace results/scientist/sonnet-audit-live.json
make remeasure
```

The first command validates each digest, reconstructs the prompt at every turn, checks the requested settings against the frozen designs, counts exposures and prices the recorded usage. It regenerates the blind measurements and scores. The second prints one public decision history. The third reissues Sonnet’s original actions through the kit and checks whether the same discrepancies are measurable. It leaves the transcript unchanged. Pass another broad trace to `campaign/remeasure.py` to change runs. The separate `make replay-mcp` exercises the original fixed registration protocol.

## Ask Claude to run a fresh investigation

Use the locked environment from `uv sync --extra dev` on Linux or macOS. Set the two variables in an ignored, private `.env` file or export them from a secret manager. The file reader accepts simple `NAME=value` lines.

```text
CLAUDE_API_KEY=your_anthropic_api_key
VALENCY_TOKEN=your_valency_bearer_token
```

Get a [Valency access token](https://docs.valency.io/guides/api/). The local controller sends it only to Valency’s Streamable HTTP MCP endpoint. Claude requests a search and the controller calls only `semantic_search_papers`. Anthropic receives the scientific prompt, measurements and the returned title, identifier, DOI and first 850 abstract characters for up to three records per search. A run can request two searches. Credentials never enter the prompt. No external publication, repository tool or code execution is available to Claude.

**The following commands incur charges.** Start with one paired comparison. Each condition starts in a fresh instrument session and a separate model conversation.

```bash
.venv/bin/python campaign/compare_scientists.py --paid --models claude-sonnet-5-5 --directory runs/my-pair
```

Open `runs/my-pair/REPORT.md` for selected issues, supporting measurements, rejected alternatives and interventions. Each JSON file contains the decision record. Fresh runs vary with model sampling, instrument noise and changing literature. Set `TEMVIEW_ROOT` to a separate compatible checkout to audit another revision. An adapter for other instruments would need its own settings, controls and extractors.

To repeat all three pairs twice, use fresh directories. The default is sequential execution. The archived runs used six workers, each with its own kit session.

```bash
.venv/bin/python campaign/compare_scientists.py --paid --directory runs/round1
.venv/bin/python campaign/compare_scientists.py --paid --directory runs/round2
.venv/bin/python -m mic3.scientist.replay runs/round1
```

Use `--arms none` for an API-only audit. Use `--arms live` for live Valency search. Both have the same menu, calibration controls, objectives, 20 acquisitions, seven decisions and 4,096 output tokens per call. Live search consumes decision turns. The model never sees the archive in the no-search condition, though the underlying experimental menu reflects historical literature work in both. The controller freezes the selected settings, rationale, quantitative prediction and prior results before acquisition. Real settings reference validated registry hashes. Additional follow-ups such as waiting and toggling realism are exploratory contrasts.

If no valid report is returned after seven decisions, both arms allow one 12,288-token report-only call. This fallback was added after observing truncation. It can only summarize the successful observations and preserves the initial trace and failures. All four broad Fable runs, one Sonnet live audit and one blind Fable run needed it. One Fable response adds a citation note after its JSON report. That note is retained in the receipt. The first Fable run without search used 13 acquisitions. All other broad audits used 20. The pilots and blind runs have individual costs and acquisition counts in the [run index](results/scientist/REPORT.md).

[Standard API prices](https://platform.claude.com/docs/en/about-claude/pricing) used for input/output per million tokens were $2/$10 for Sonnet, $4/$20 for Opus and $8/$40 for Fable. The client reserves an upper estimate before each request and reconciles usage in `runs/scientist-spend.json` under a file lock. Uncertain failures retain the reservation. The $40 ceiling is local to this checkout and rate table. It cannot limit other applications, changes in pricing, Valency charges or taxes. Confirm provider limits before paying. All 176 recorded message IDs are unique. Hashes detect inconsistent edits but cannot authenticate authorship or prove a timestamp.

## Reading the TEM-view comparison

We counted each established symptom once per run after matching the model's final claim to its own observations. The [offline scorer](src/mic3/scientist/replay.py) independently screens the measurements. The automatic screen is descriptive on a fresh checkout. Review the report before treating any symptom as a defect.

| ID | Evidence required by the screen |
|---|---|
| 01 | Nonzero current, image-fit excess over 75 Å² in magnitude, and agreement with the difference of squared readbacks within 75 Å² for at least one setting |
| 02 | Two realistic exports equal one another and the ideal array |
| 03 | At higher source size the unlabelled probe stays within 0.01 Å and image SD falls over 5% |
| 04 | Two realistic exports match one another, differ from ideal and have residual correlation above 0.99 without toggling realism |
| 05 | State disagrees with the command while the bridge agrees and the resolved disc is within 1.5 pixels |

The [second live Opus report](results/scientist/rep2/opus-audit-live.json) also flagged a 169 Å² image-fit versus readback difference at 300 kV. A single fit does not isolate a simulator defect from an estimator bias. We counted one matched-variance failure. The [Opus pilot](results/scientist/opus-tem.json) reported EELS residual correlation of 0.868. Two different spectra compared to a shared ideal cannot establish frozen stochastic noise. That pilot also mistook the common registration hash for a mode collision. A single registration covers multiple grid points. These interpretations remain visible and uncredited.

The [Sonnet trace](results/scientist/sonnet-audit-live.json) illustrates what literature contributed. Hu and Tanaka identify destabilizing variables. The [magnetic-lens derivation](findings/01-lens-current/REPORT.md) supplies their relative weights. The instrument supplies the fitted variance. A separate [abTEM check](campaign/check_multislice.py) tests the contrast consequence. Verbeeck and colleagues motivated the distinction between source broadening and a coherent probe. The supplied abstract also cautions against assuming a Gaussian source universally. Every live citation ID matched a returned record. This check does not assess whether every sentence in a model report follows from its citation.

## Blind controls

```bash
.venv/bin/python campaign/scientist_trials.py --paid --model claude-sonnet-5-5 --seed 9137 --directory runs/blind
.venv/bin/python -m mic3.scientist.replay runs/blind --write
```

Repeat with `claude-opus-5-5` and `claude-fable-5-2` for the whole comparison. Use another seed to shuffle the devices and generate fresh shot noise. The [fixture generator](src/mic3/scientist/blind.py) is isolated from model inputs. It produces six instruments with 192 × 96 Poisson samples per exposure, a 2.4 Å grating and a 30 Å RMS focal floor. The planted conditions are clean, 22% excess current sensitivity, reused counting noise, 20% scale error, aliasing at 1.6 Å per pixel and three simultaneous defects. The prompt names candidate categories but omits their prevalence, mapping, magnitudes, seed and answer key. These are author-designed cases held out from the prompt. No independent external test set was used.

| Evidence available | Sonnet | Opus | Fable |
|---|---:|---:|---:|
| None | 6/6 | 6/6 | 6/6 |
| Live Valency | 6/6 | 6/6 | 6/6 |
| Live Valency, pitch withheld | 4/6 | 4/6 | 6/6 |
| Nine static passages | 6/6 | 6/6 | 6/6 |
| Searchable archive | 6/6 | 6/6 | 6/6 |
| Searchable archive, pitch withheld | 4/6 | 4/6 | 6/6 |

Exact credit requires the complete fault set and correct decision on withholding scale. An omitted abstention flag means no explicit abstention. Sonnet omitted four flags in each of two archived-literature runs. No model raised a false alarm on this panel. Every model withheld scale on the aliased device. In both reduced-metadata arms Sonnet and Opus also withheld two real calibration errors. Fable inferred them correctly, although the weaker evidence warrants caution. The fixed analytical baseline with two 1 ppm frames and one 3 ppm frame per instrument also scored 6/6 in 18 acquisitions. This easy panel shows no model advantage over that baseline.

Each predicted fault invokes a corresponding simulated repair. The evaluator reruns the analytical screen on the repaired instruments and counts those with no remaining observable faults. This is an idealized intervention test. The actual TEM-view patches have [separate isolated and combined validation](results/patch_validation.json). Explanations are available for human review and have no automated quality score.
