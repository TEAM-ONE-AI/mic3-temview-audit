BACKEND ?= local
PY ?= uv run --extra dev python
export MLFLOW_EXPERIMENT_NAME ?= mic3-temview-audit
export MLFLOW_TRACKING_URI ?= http://127.0.0.1:5000

.PHONY: test eval run sync-reqs

test:
	$(PY) -m pytest -q

eval:
	$(PY) -m mic3.evals.run --output results/eval_summary.json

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
