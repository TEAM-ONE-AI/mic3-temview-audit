# The open TEM-view investigation

[Comparison](results/validator/comparison.png) · [Raw model reports](results/validator/REPORT.md) · [Scored outcomes](results/validator/scorecard.json) · [Independent controls](results/validator/locks/metric_checks.json)

## The question

Could Claude find an instrument defect without seeing our earlier tests? We provided the official Challenge 4 README, the output of four public kit calls, a Python interface and the same resource limits. The complete input is reconstructible from each trace. Our prompt supplied no experimental menu, candidate defects, equations or tolerances. The official brief itself names areas worth testing, including stability and counting statistics. This measures rediscovery on a public simulator. There is no way here to exclude prior exposure during model training.

### Two decisions worth replaying

**An equation failure.** [Opus with Valency](results/validator/opus-live.json) started with a mixed focal-spread experiment. Its first residual at 200 kV was about 16%. It registered a second design with the source width set to 0.05 eV, zero voltage instability and a current-dominated spread. With 100 ppm current instability the model predicted 2,400 Å and measured 2,793 Å. Turn 9 reproduced the discrepancy on a fresh instrument. The [retrieved abstract](https://doi.org/10.1016/j.ultramic.2012.01.008) identifies chromatic aberration and beam energy spread. The model derived the separate current coefficient. Our [independent matched-variance experiment](findings/01-lens-current/REPORT.md) removes ambiguity about the overall chromatic coefficient. The [abTEM check](results/audit/multislice.json) quantifies the effect on graphene. No model used its optional oracle calls.

**A result worth withdrawing.** In [Fable without search](results/validator/fable-none.json), turns 13–14, the EELS log-ratio thickness estimate scaled with a fitted log–log slope of 0.651 instead of 1. Fable noticed saturation, reduced current from 100 to 10 pA and repeated the series. With no clipped channels the slope was 0.989. The apparent error disappeared. This supports a thickness trend on silicon over 30–120 nm. It does not validate the full loss distribution.

## What the comparison measures

Each cell used one independent conversation with a 50-acquisition cap including fresh reproductions, 18 decisions and a 6,144-token output limit per decision. All six sessions finished in 17 turns. Each code block got a new kit session. The live arm had up to five searches, which consumed turns. A separate [Sonnet pilot](results/validator/pilot.json) tested the interface and is excluded from all six-cell scores. We added an XML-envelope parser and optional abTEM support after the pilot.

| Model and trace | Issue | Registered domains tested | Acquisitions | Issues per 10 acquisitions | Issues per USD |
|---|---|---|---:|---:|---:|
| [Sonnet 5.5 off](results/validator/sonnet-none.json) | Missing noise * | Optics, detectors | 46 | 0.22 | 2.13 |
| [Sonnet 5.5 live](results/validator/sonnet-live.json) | Current coefficient | Optics, contrast, detectors | 30 | 0.33 | 1.79 |
| [Opus 5.5 off](results/validator/opus-none.json) | Current coefficient | Optics, contrast, spectroscopy, probe | 24 | 0.42 | 0.93 |
| [Opus 5.5 live](results/validator/opus-live.json) | Current coefficient | Optics, contrast | 20 | 0.50 | 0.94 |
| [Fable 5.2 off](results/validator/fable-none.json) | Missing noise | Optics, detectors, spectroscopy | 40 | 0.25 | 0.25 |
| [Fable 5.2 live](results/validator/fable-live.json) | Missing noise | Optics, detectors | 46 | 0.22 | 0.28 |

The unit of credit is one distinct supported core claim per session. Across sessions these were **two known discrepancies**, 01 and 02. We counted no new finding and no false core claim among six submissions. The fraction of unsupported core reports was 0/6. A classical false-positive rate would require a known denominator of true negatives. Qualified controls and rejected hypotheses remain in the traces. Domain counts include registered experiments, even where an assumption failed. A mode used only as a control adds no domain.

**Six of six** submitted programs reproduced their scalar on a fresh kit session. **Five of six** passed the separate test of whether correcting the relevant physics rescues the metric. For 01 we replaced only the focal-spread readback with the independent magnetic-lens calculation. For 02 we simulated a unit-gain counting draw on each realistic image. These controls are separate from the source patch checks.

\* Sonnet without search correctly found exact equality across two TEM doses. Its high-pass slope also flagged a synthetic counting control because gold texture contributes to the same statistic. The residual was 0.251 against tolerance 0.05. Its final dose range also differed from registration. We credit the identical exports and reject the slope as a quantitative noise test. Two earlier nonfinite slopes caused the worker to exit before printing. We changed the diagnostic during the campaign, retained the failures and replay those two turns with the original JSON behavior. An unresolved identifier in several programs and truncated or malformed responses also consumed turns. There were no free acquisition retries.

### Literature contribution

All 13 live registrations reference a passage returned before registration. All four IDs cited across the three live submissions resolve to retrieved records. We checked support separately. Only the detector submission has direct abstract support for the central stochastic mechanism. Neither optics submission retrieved the exact relativistic weighting. Thus 3/3 submissions have traceable references, 1/3 has direct support for the disputed physical mechanism and none derives its entire numerical test from an abstract alone. Both arms obtained three supported reports. There is no measured discovery advantage for retrieval in this small comparison.

[Opus’s contrast experiments](results/validator/opus-live.json) illustrate a limitation. The [single-atom ADF paper](https://doi.org/10.1017/S1431927611012074) tabulates an exponent that depends on atomic number and detector geometry. Its returned abstract gives no numerical range of 1.5–1.9, despite the model’s attribution. Opus dropped its Au/Si mean-intensity comparison after observing little response to doubling thickness. It then used a within-image SrTiO₃ ratio. Normalization, site occupancy and dynamical effects remain confounders. The [decision log](provenance/PROVENANCE.md) distinguishes the papers, model assumptions and measured outcomes.

## How to run it

Use Linux with libseccomp.so.2, Python 3.13, Node.js 24 and the locked dependencies. Follow [repository setup](README.md#reproduce). The recorded Linux worker uses a default-deny seccomp filter. A system without that facility cannot run generated analysis code. The receipt-only command needs neither vendor checkout nor credentials.

```bash
.venv/bin/python -m mic3.validator.replay
make open-replay
make open-checks
make open-patches
```

- The first command checks seals, prompt reconstruction, registration order, acquisition counts and pricing.
- `open-replay` executes every saved program with content-addressed arrays and metadata instead of live instruments. It checks RPC order, errors and scalar results and reports exact stdout counts. No external service is involved.
- `open-checks` reacquires the six submissions and evaluates the analytical controls. `open-patches` independently validates the locked evidence and reissues the successful edits on disposable archives. These two commands need the pinned kit and simulator. Patch checks can take several minutes.
- `make open-score` rebuilds the figure from the reviewed table. The table contains human scientific judgments about these six sessions. Do not apply those labels to new runs.

### Fresh paid investigations

Set `CLAUDE_API_KEY` and `VALENCY_TOKEN` in the ignored local `.env` file. Use simple `NAME=value` lines. Keep this file private. The no-search option needs only the Claude key. The controller calls [Valency MCP](https://docs.valency.io/guides/api/) directly over authenticated Streamable HTTP. It sends at most three abstract excerpts per search to Claude and allows a detail lookup on a returned ID. The model has no direct credential access. API charges depend on the prompts and replies. The shared local ledger reserves spend against a $40 ceiling using the [recorded standard rates](SCIENTIST.md). It cannot enforce an account-wide cap.

```bash
# One investigator
.venv/bin/python campaign/open_audit.py --paid --models claude-sonnet-5-5 --arms live --directory runs/new-audit

# Full matrix, followed by gated correction attempts
.venv/bin/python campaign/open_audit.py --paid --workers 6 --directory runs/new-matrix --fix-confirmed
```

Omit `--fix-confirmed` for discovery only. Use a fresh directory. Read its `REPORT.md` and JSON transcripts. The stored result is reproducible with the offline commands. Fresh decisions, live search rankings, shot noise and costs will vary.

## Where the boundary is enforced

1. [Discovery](src/mic3/validator/discover.py) constructs a new prompt from public inspection and that session’s own history. Each registration binds a physical law, predicted residual, tolerance, sampling control, citation when enabled and hashes of prior turns. It is persisted before experiments. The broker rejects absent or modified registrations. A hash protects consistency and does not prove scientific correctness or certify authorship.
2. [The analysis worker](src/mic3/validator/worker.py) launches in an empty directory with no inherited secrets. It preloads numerical libraries and locks system calls **before reading program text**. The kernel denies filesystem opens, networking and process creation. Only a bounded JSON pipe connects it to the [metered broker](src/mic3/validator/sandbox.py). The parent owns the public kit and caps acquisitions, method calls and quick CPU abTEM references. This is a local research harness, not a hosted service for adversarial tenants.
3. A submission must reacquire data in a new session and repeat an earlier out-of-tolerance residual with matching sign and agreement within the larger of the registered tolerance or 5% of the earlier magnitude. The scalar is model-defined. A reproducible scalar alone never grants source access.
4. [The separate gate](src/mic3/validator/gate.py) requires six sealed runs, a repeated discrepancy, a successful independent counterfactual and a standalone physical check. The implemented automatic validators cover 01 and 02 only. A novel report remains a candidate pending a new independent physical test. For this campaign we selected one live submission per distinct issue. The optional paired workflow deduplicates by the first matching control. Pre-existing checks are available to the evaluator after discovery, never to the scientist.
5. [The fixer](src/mic3/validator/fix.py) starts a separate Opus conversation and revalidates the lock. Only then can it search and read JavaScript in a temporary pinned export. It proposes exact text replacements. The controller generates unified diffs, applies them in disposable copies and runs Node with restricted file access, blocked networking and a minimal environment. A pass requires the submitted metric, an independent physical regression and the original 107 passing points. The pinned checkout receives no candidate edits.

### Closing the loop

| Locked reproduction | Independent fix trial | Before → after | Regression |
|---|---|---|---|
| [01 · current](results/validator/locks/01/repro.py) | [Opus trace](results/validator/locks/01/fix.json) · [diff](results/validator/locks/01/candidate.patch) | +16.37% → below 10⁻¹⁰ | 107/107 |
| [02 · noise](results/validator/locks/02/repro.py) | [Expanded Opus trace](results/validator/locks/02/expanded.json) · [diff](results/validator/locks/02/expanded.patch) | −1.000 → +0.0097 | 107/107 |

The reviewed standalone scripts intentionally assert the physically correct result and fail on the original pin. Run them from the repository root. Inspect generated programs before executing them outside the sandbox.

The lens fix passed on the first attempt. The [first detector fixer](results/validator/locks/02/fix.json) used all three attempts without passing the full suite. We then gave a fresh engineering session the already confirmed six-mode scope, the unit-gain acceptance model and the required consistency of the 4D outputs. It passed on its first edit. This second trial had more engineering guidance. These are separate patch validations. The detector model assumes unit gain and collection, and the TEM diffractogram is still computed from the clean image. The candidate is illustrative and has not been submitted upstream.
