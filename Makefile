TITLE := Symbolic cognition across minds and machines
REPORT := reports/$(TITLE).md
BIB := bibliography/references.bib
BUILD := build
PYTHON_VALIDATE ?= python3
HARNESS_PYTHON ?=
HARNESS_IMPORTS := import pytest, hypothesis, z3, clingo, pydantic, jsonschema

.PHONY: validate validate-strict verify-bib pdf html clean test-harness

validate:            ## offline checks: front matter, citation keys, Marr tags, framing report
	$(PYTHON_VALIDATE) scripts/validate_repo.py

validate-strict:     ## as validate, but unverified notes are errors
	$(PYTHON_VALIDATE) scripts/validate_repo.py --strict-notes

verify-bib:          ## network: re-check DOIs and titles against Crossref
	$(PYTHON_VALIDATE) scripts/verify_bib.py

test-harness:        ## run symbolic harness pytest suite (M1/M2 + Track-1 regressions + coverage gate)
	@py="$(HARNESS_PYTHON)"; \
	if [ -z "$$py" ]; then \
	  for cand in ".venv/bin/python" "$(if $(VIRTUAL_ENV),$(VIRTUAL_ENV)/bin/python,)" "$$(command -v python3 2>/dev/null)"; do \
	    if [ -n "$$cand" ] && [ -x "$$cand" ] && "$$cand" -c "$(HARNESS_IMPORTS)" >/dev/null 2>&1; then \
	      py="$$cand"; break; \
	    fi; \
	  done; \
	else \
	  "$$py" -c "$(HARNESS_IMPORTS)" >/dev/null 2>&1 || { \
	    echo "ERROR: HARNESS_PYTHON='$$py' is missing, not executable, or lacks required packages (pytest, hypothesis, z3, clingo, pydantic, jsonschema)." >&2; \
	    exit 1; \
	  }; \
	fi; \
	if [ -z "$$py" ]; then \
	  echo "ERROR: No Python interpreter with pytest, hypothesis, z3, clingo, pydantic, jsonschema found." >&2; \
	  echo "Install with: python3 -m venv .venv && .venv/bin/python -m pip install -c constraints-harness.txt -e '.[dev]'" >&2; \
	  echo "Or pass HARNESS_PYTHON=/path/to/python or activate VIRTUAL_ENV." >&2; \
	  exit 1; \
	fi; \
	echo "Using HARNESS_PYTHON=$$py"; \
	PYTHONPATH=src "$$py" -m pytest tests/fable_harness -v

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
