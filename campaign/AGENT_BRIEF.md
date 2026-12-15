# Domain-agent brief — TEM-view physics audit (Stage A, black-box)

You are one of five parallel domain auditors in `/Users/edu/mic3-temview-audit` (shared checkout; other agents work
in other domains at the same time). Goal: find **physically wrong behaviour in the TEM-view digital twin** and prove
it with pre-registered, literature-grounded, quantitative evidence. Also confirm what is right (a clean
"consistent" verdict is a valid result and feeds the eval).

## Hard rules (scientific integrity — violating these invalidates the submission)
1. **Black box.** Never read, grep, cat, or import anything under `data/vendor/TEM-view/js/`, `data/vendor/TEM-view/src/`,
   `data/vendor/TEM-view/tools/temview-py/` internals, `data/vendor/TEM-view/tools/abtem-bridge/` source, or the kit's
   `patches/`. Never open `data/vendor/TEM-view-hackathon-2026/challenges/01*, 02*, 03*, 05*`. Interact with TEM-view only
   through `temview_kit` public methods (`set, set_profile, use_preset, aberrations, acquire, abtem_request,
   fit_ctf_image, profile, profile_fields, state, info, step, structure, load_xyz, fresh_specimen, challenge, analyze,
   footprint, command`) — in practice via `mic3.instrument.Instrument` (`inst.tem` is the raw kit microscope) — and
   via `temview_abtem.simulate` (through `mic3.instrument.abtem_oracle`). Docstrings via `help()` are fine.
2. **Literature first.** Every quantitative claim must come from a hypothesis registered through the gate
   (`python -m mic3.audit.cli register <spec.json>`) **before** the sweep that tests it, with a real citation you retrieved
   via the **Valency MCP** tools (`mcp__valency__semantic_search_papers`, `search_by_abstract`, ... — load them with
   ToolSearch `select:` first). Quote the passage verbatim from the returned abstract; use the returned `url`.
   Textbook equations (Kirkland, Reimer, Williams & Carter, Egerton) go in `supporting_refs`.
   Short exploratory acquisitions to learn array shapes, calibrations, which specimens/modes work are allowed, but
   do not "peek-then-predict": pre-register the prediction before running the quantitative comparison.
3. **Registry is immutable.** If a design was flawed (wrong k-window, bad extractor), register a revised hypothesis
   with a new title suffix (`... (v2)`) and say in `claim` why; never edit files under `results/audit/hypotheses/`.
4. **Rule out artifacts before calling a bug:** Nyquist/pixel sampling, finite FOV, convention mismatches (rms vs 1/e
   vs FWHM, mm vs µm, sign of defocus, semi-angle vs full angle, k = 1/d vs 2π/d), extractor bias (validate new
   extractors on a synthetic known-answer signal in a test), noise. Use the abTEM oracle as an independent reference
   where supported (bridge supports specimens au, si, sto, gr; modes tem, stem, 4d, diff, cbed. TEM/diff ~8 s per
   simulation; STEM ~6 min per 32x32 scan on CPU — use STEM sparingly, small FOV).
5. **No git commits, no pushes.** The lead integrates and commits. Do not edit files owned by others (below).
6. Compute etiquette: `export OMP_NUM_THREADS=8`; do not use GPUs; keep total runtime of any single command < 20 min.

## Harness (read these files first; ~10 min)
- `SPEC.md`, `data/vendor/TEM-view-hackathon-2026/challenges/04-physics-audit/{README.md,REPORT_TEMPLATE.md}`
- `src/mic3/physics.py` (theory + conventions), `src/mic3/instrument/{client,observables,abtem_oracle,synthetic}.py`,
  `src/mic3/audit/{hypothesis,measures,runner,report,expr,cli}.py`, `tests/test_audit_gate.py` (spec examples).
- Worked example: `campaign/specs/h01_temporal_envelope.json` and its sweep in `results/audit/sweeps/`.
- Config keys for sweeps: plain `tem.set` settings (`mode, specimen, kV, defocus_nm, fov_nm, dose, realistic,
  corrector, convergence_mrad, detector, camera_length_mm, temperature_K, thickness_nm, tilt_x_deg, eels_*, ...` —
  see `inst.info()["settings"]`), `profile.<field>` (see `inst.profile_fields()`), `ab.<A1|B2|A2|A3|Cs_um>`.
  Each acquisition starts from `reset()` (preset generic200, fresh specimen, zero aberrations, realistic=False).
- Prediction expressions: whitelisted functions in `mic3.audit.expr.FUNCTIONS`; variables = config keys with
  `.`→`_` (e.g. `profile_Cc`), reference config as `ref_<key>`, plus `constants`. Observable args may be
  `"=expr"` strings evaluated per point.

## Where your code goes (avoid edit collisions)
- New measures: `src/mic3/audit/measures_<domain>.py` (auto-imported). Use the `@measure(...)` decorator from
  `mic3.audit.measures`; put new pure extractors in the same file (keep them numpy/scipy-only and list them in
  `inline=` only if they live in `mic3.instrument.observables`; otherwise make `repro=` self-contained).
- New theory functions for expressions: define in your measures file and register:
  `from mic3.audit.expr import FUNCTIONS; FUNCTIONS["my_fn"] = my_fn`.
- Specs: `campaign/specs/<domain>_hNN_<slug>.json`. Tests: `tests/test_<domain>.py` (known-answer tests for every new
  extractor). Scratch scripts: `campaign/scratch/<domain>/` (not committed unless useful).
- Only if you find a genuine bug in shared harness files, make the minimal fix and report it explicitly.

## Workflow per hypothesis
Valency search → write spec → `register` → `sweep` → if *discrepant*: diagnose (controls, extractor validation,
oracle `python -m mic3.audit.cli oracle <id>`), possibly a refined v2 hypothesis or a dedicated differential test →
if confirmed: `python -m mic3.audit.cli report <id> --title "..." --impact "..." --evidence "..."` (writes
`findings/NN-slug/`). Impact must state who notices and the error in physical units. Leave `--fix` empty (Stage B
comes later, after independent review).

## What to return (final message, <= 400 words)
Table of hypotheses: id, law, verdict, key numbers (theory vs TEM-view vs abTEM, units). Then: confirmed findings
(with finding dir), suspected-but-unconfirmed anomalies, harness bugs/changes you made, files you created.
