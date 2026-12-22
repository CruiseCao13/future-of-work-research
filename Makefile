PYTHON ?= python3.13
P := .venv/bin/python
RSCRIPT ?= Rscript
export MPLBACKEND = Agg
export PYTHONHASHSEED = 0

.PHONY: setup collect clean-data validate analyse figures reports test reproduce verify-r monitor collect-opportunity

setup:
	$(PYTHON) -m venv .venv
	$(P) -m pip install -r requirements.lock
	$(P) -m pip check

collect:
	$(P) -m src.collectors.singapore

collect-opportunity:
	$(P) -m src.opportunity.collect

clean-data:
	$(P) -m src.singapore clean

validate:
	$(P) -m src.validation.frozen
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
	$(P) -m src.expansion.analyse
	$(P) -m src.markets.analyse
	$(P) -m src.mobility.analyse
	$(P) -m src.opportunity.tenders
	$(P) -m src.opportunity.buildings
	$(P) -m src.opportunity.economics
	$(P) -m src.opportunity.routes
	$(P) -m src.access.analyse
	$(P) -m src.atlas.analyse
	$(P) -m src.ownership.analyse
	$(P) -m src.viability.energy
	$(P) -m src.viability.scope
	$(P) -m src.viability.rights
	$(P) -m src.viability.demand
	$(P) -m src.viability.capital
	$(P) -m src.gates.analyse
	$(P) -m src.options.education
	$(P) -m src.stock.analyse
	$(P) -m src.claims.analyse
	$(P) -m src.options.bridge
	$(P) -m src.options.budget

figures:
	$(P) -m src.hiring.analyse
	$(P) -m src.contrasts
	$(P) -m src.industry.analyse --figures
	$(P) -m src.comparison.figures
	$(P) -m src.visualisation.singapore
	$(P) -m src.expansion.analyse
	$(P) -m src.markets.analyse
	$(P) -m src.mobility.analyse
	$(P) -m src.opportunity.figures
	$(P) -m src.viability.figure
	$(P) -m src.stock.figure

reports:
	$(P) -m src.options.practice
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
	$(RSCRIPT) --vanilla src/expansion/verify.R
	$(RSCRIPT) --vanilla src/markets/verify.R
	$(RSCRIPT) --vanilla src/mobility/verify.R
	$(RSCRIPT) --vanilla src/opportunity/verify.R
	$(RSCRIPT) --vanilla src/access/verify.R
	$(RSCRIPT) --vanilla src/atlas/verify.R
	$(RSCRIPT) --vanilla src/ownership/verify.R
	$(RSCRIPT) --vanilla src/viability/verify.R
	$(RSCRIPT) --vanilla src/gates/verify.R
	$(RSCRIPT) --vanilla src/stock/verify.R
	$(RSCRIPT) --vanilla src/claims/verify.R
	$(RSCRIPT) --vanilla src/options/verify.R

monitor:
	$(P) -m src.monitor

reproduce:
	$(MAKE) clean-data
	$(MAKE) analyse
	$(MAKE) figures
	$(MAKE) reports
	$(MAKE) validate
	$(MAKE) test
