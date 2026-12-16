BACKEND ?= local
PY ?= uv run --extra dev python
export MLFLOW_EXPERIMENT_NAME ?= mic3-temview-audit
export MLFLOW_TRACKING_URI ?= http://127.0.0.1:5000

.PHONY: test eval run sync-reqs

test:
	$(PY) -m pytest -q

eval:
	$(PY) -m mic3.evals.run --output results/eval_summary.json
	$(PY) campaign/plot_eval.py

run:
	@echo "Dispatching temview-audit with BACKEND=$(BACKEND) MLFLOW_EXPERIMENT_NAME=$(MLFLOW_EXPERIMENT_NAME)"

sync-reqs:
	uv export --no-hashes --no-dev -o requirements.txt

.PHONY: findings multislice verify
findings:
	@set -e; for file in findings/[0-9][0-9]-*/repro.py; do $(PY) "$$file"; done

multislice:
	OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 $(PY) campaign/check_multislice.py

verify: test eval findings multislice

.PHONY: replay-mcp verify-patches notebook
replay-mcp:
	$(PY) campaign/replay_mcp.py

verify-patches:
	OPENBLAS_NUM_THREADS=1 $(PY) campaign/verify_patches.py

notebook:
	uv run --extra dev --with nbclient --with ipykernel python campaign/execute_notebook.py

.PHONY: replay-scientist
replay-scientist:
	$(PY) -m mic3.scientist.replay

.PHONY: remeasure
remeasure:
	OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 $(PY) campaign/remeasure.py

.PHONY: open-replay open-score
open-replay:
	$(PY) -m mic3.validator.replay --execute

open-score:
	$(PY) campaign/open_score.py

.PHONY: open-checks
open-checks:
	OPENBLAS_NUM_THREADS=1 $(PY) campaign/open_checks.py

.PHONY: open-patches
open-patches:
	OPENBLAS_NUM_THREADS=1 $(PY) campaign/replay_open_patches.py

.PHONY: native-replay native-patches native-score
native-replay:
	$(PY) -m mic3.validator.audit_log --execute

native-patches:
	OPENBLAS_NUM_THREADS=1 $(PY) -m mic3.validator.repair --retest results/native

native-score:
	$(PY) campaign/native_score.py
