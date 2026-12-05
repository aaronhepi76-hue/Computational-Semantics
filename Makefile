TITLE := Symbolic cognition across minds and machines
REPORT := reports/$(TITLE).md
BIB := bibliography/references.bib
BUILD := build

.PHONY: validate validate-strict verify-bib pdf html clean

validate:            ## offline checks: front matter, citation keys, Marr tags, framing report
	python3 scripts/validate_repo.py

validate-strict:     ## as validate, but unverified notes are errors
	python3 scripts/validate_repo.py --strict-notes

verify-bib:          ## network: re-check DOIs and titles against Crossref
	python3 scripts/verify_bib.py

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
