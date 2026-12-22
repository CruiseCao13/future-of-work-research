PYTHON ?= python3.13
P := .venv/bin/python
RSCRIPT ?= Rscript
export MPLBACKEND = Agg
export PYTHONHASHSEED = 0

.PHONY: setup collect clean-data validate analyse figures reports test reproduce verify-r monitor

setup:
	$(PYTHON) -m venv .venv
	$(P) -m pip install -r requirements.lock
	$(P) -m pip check

collect:
	$(P) -m src.collectors.singapore

clean-data:
	$(P) -m src.singapore clean

validate:
	$(P) -m src.validation.registry
	$(P) -m src.validation.links
	$(P) -m src.validation.audit

analyse:
	$(P) -m src.singapore analyse
	$(P) -m src.hiring.analyse
	$(P) -m src.contrasts
	$(P) -m src.industry.analyse
	$(P) -m src.comparison.analyse
	$(P) -m src.profiles
	$(P) -m src.scenarios.compare

figures:
	$(P) -m src.hiring.analyse
	$(P) -m src.contrasts
	$(P) -m src.industry.analyse --figures
	$(P) -m src.comparison.figures
	$(P) -m src.visualisation.singapore

reports:
	$(P) -m src.validation.publication
	$(P) -m src.validation.links

test:
	.venv/bin/ruff check src tests
	$(P) -m pytest -q

verify-r:
	$(RSCRIPT) --vanilla R/verify.R
	$(RSCRIPT) --vanilla src/hiring/verify.R
	$(RSCRIPT) --vanilla src/industry/verify.R
	$(RSCRIPT) --vanilla src/comparison/verify.R

monitor:
	$(P) -m src.monitor

reproduce:
	$(MAKE) clean-data
	$(MAKE) analyse
	$(MAKE) figures
	$(MAKE) reports
	$(MAKE) validate
	$(MAKE) test
