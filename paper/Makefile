LATEXMK ?= latexmk
LATEXMKFLAGS ?= -pdf -interaction=nonstopmode -halt-on-error
TECTONIC ?= tectonic
PDFLATEX ?= pdflatex
BIBTEX ?= bibtex

SECTION_SOURCES := abstract.tex \
	01-introduction.tex 02-background.tex 03-diagnosis.tex 04-design.tex \
	05-evaluation.tex 06-related.tex 07-conclusion.tex
FLOAT_SOURCES := $(wildcard floats/*.tex)
TABLE_SOURCES := $(wildcard tables/*.tex)
SCAFFOLD_FIGURE_PDFS := \
	figures/conceptual/v2_stock_vs_steal.pdf \
	figures/generated/v2_steering.pdf \
	figures/generated/v2_wake_cost.pdf \
	figures/generated/v2_blocking.pdf \
	figures/generated/v2_gate_a.pdf \
	figures/generated/v2_gate_b.pdf
V3_FIGURE_PDFS := $(wildcard figures/conceptual/v3_*.pdf) \
	$(wildcard figures/generated/v3_*.pdf)

.PHONY: all figures clean distclean

all: main.pdf

main.pdf: main.tex $(SECTION_SOURCES) $(FLOAT_SOURCES) $(TABLE_SOURCES) \
	$(SCAFFOLD_FIGURE_PDFS) $(V3_FIGURE_PDFS) reference.bib
	@if command -v $(LATEXMK) >/dev/null 2>&1; then \
		$(LATEXMK) $(LATEXMKFLAGS) main.tex; \
	elif command -v $(TECTONIC) >/dev/null 2>&1; then \
		$(TECTONIC) main.tex; \
	elif command -v $(PDFLATEX) >/dev/null 2>&1 && \
	     command -v $(BIBTEX) >/dev/null 2>&1; then \
		$(PDFLATEX) -interaction=nonstopmode -halt-on-error main.tex && \
		$(BIBTEX) main && \
		$(PDFLATEX) -interaction=nonstopmode -halt-on-error main.tex && \
		$(PDFLATEX) -interaction=nonstopmode -halt-on-error main.tex; \
	else \
		echo "No supported TeX toolchain found (latexmk, tectonic, or pdflatex+bibtex)."; \
		exit 1; \
	fi

figures:
	@if [ -f ../scripts/paper/make_figures.py ]; then \
		python3 ../scripts/paper/make_figures.py --all; \
	else \
		echo "Figure generator not present yet; scaffold contains no generated figures."; \
	fi

clean:
	@if command -v $(LATEXMK) >/dev/null 2>&1; then \
		$(LATEXMK) -c main.tex; \
	else \
		$(RM) main.aux main.bbl main.bcf main.blg main.fdb_latexmk \
			main.fls main.log main.out main.run.xml main.toc; \
	fi

distclean:
	@$(MAKE) clean
	$(RM) main.pdf
