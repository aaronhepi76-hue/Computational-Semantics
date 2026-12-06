TITLE := Symbolic cognition across minds and machines
REPORT := reports/$(TITLE).md
BIB := bibliography/references.bib
BUILD := build
HARNESS_VENV_PYTHON := /home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/venv/bin/python
HARNESS_PYTHON ?= $(shell [ -x "$(HARNESS_VENV_PYTHON)" ] && echo "$(HARNESS_VENV_PYTHON)" || echo python3)

.PHONY: validate validate-strict verify-bib pdf html clean test-harness

validate:            ## offline checks: front matter, citation keys, Marr tags, framing report
	python3 scripts/validate_repo.py

validate-strict:     ## as validate, but unverified notes are errors
	python3 scripts/validate_repo.py --strict-notes

verify-bib:          ## network: re-check DOIs and titles against Crossref
	python3 scripts/verify_bib.py

test-harness:        ## run symbolic harness pytest suite
	PYTHONPATH=src $(HARNESS_PYTHON) -m pytest tests/fable_harness -v

html:                ## build HTML for the report and all chapters (pandoc + citeproc)
	mkdir -p $(BUILD)
	pandoc "$(REPORT)" --citeproc --bibliography=$(BIB) --standalone --toc -o "$(BUILD)/report.html"
	pandoc review/*.md --citeproc --bibliography=$(BIB) --standalone --toc -o "$(BUILD)/review.html"

pdf:                 ## build PDF (needs a LaTeX engine)
	mkdir -p $(BUILD)
	pandoc "$(REPORT)" --citeproc --bibliography=$(BIB) --toc -o "$(BUILD)/report.pdf"
	pandoc review/*.md --citeproc --bibliography=$(BIB) --toc -o "$(BUILD)/review.pdf"

clean:
	rm -rf $(BUILD)
