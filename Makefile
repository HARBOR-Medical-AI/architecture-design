# HARBOR architecture-design build system.
#
# Documents are discovered, not registered: adding a file in the right place
# is enough. Derived from the intent-server document factory.
#
#   make            HTML for everything (needs asciidoctor; pandoc for Markdown)
#   make help       all targets

SHELL := /bin/bash
BUILD := build
TEMPLATE := templates/latex/document.tex
BIB_FILES := $(wildcard bibliography/*.bib)
FORMAT ?= html

# tectonic if present, otherwise latexmk (pdflatex + bibtex).
PDF_ENGINE ?= $(if $(shell command -v tectonic 2>/dev/null),tectonic,latexmk)

ADOC_ATTRS := -a stem=latexmath -a allow-uri-read
# A warning in a reviewed document fails its build.
STRICT := --failure-level WARN
HTML_ATTRS := $(ADOC_ATTRS) -a data-uri -a toc=left -a sectanchors -a icons=font
# Every HTML page links the paper stylesheet and the site's layout
# (templates/html/latex-paper.css, site.css), laid over Asciidoctor's own. They
# are copied once to the root of build/html; each page reaches them through
# cssroot, the way up from the page's directory.
HTML_ATTRS += -a docinfo=shared-head -a docinfodir=$(CURDIR)/templates/html
PAPER_CSS := $(BUILD)/html/latex-paper.css $(BUILD)/html/site.css
PANDOC_FLAGS := -V lang=en --syntax-highlighting=none

# ---------------------------------------------------------------- discovery

DIMENSIONS := $(patsubst architecture/%/README.adoc,%,$(wildcard architecture/*/README.adoc))
# The decisions target already names the records index in decisions/README.adoc.
REPO_DOCS := $(patsubst docs/%.adoc,%,$(filter-out docs/decisions.adoc,$(wildcard docs/*.adoc)))
# A supplement is any other AsciiDoc file beside a chapter's README.adoc. It is
# built as <chapter>-<name>, for example deployment-sizing.
SUPPLEMENT_SRCS := $(filter-out %/README.adoc,$(wildcard architecture/*/*.adoc))
SUPPLEMENTS := $(subst /,-,$(patsubst architecture/%.adoc,%,$(SUPPLEMENT_SRCS)))
MANAGEMENT := $(patsubst management/%/README.adoc,management-%,$(wildcard management/*/README.adoc))
DECISION_SRCS := $(filter-out decisions/README.adoc,$(wildcard decisions/*.adoc))
DECISIONS := $(addprefix decision-,$(basename $(notdir $(DECISION_SRCS))))
# An MVP is a directory under mvps/ whose README.adoc is the record; the other
# files in the directory are its dependencies. TEMPLATE/ is copied for a new
# MVP and is not built.
MVP_DIRS := $(filter-out TEMPLATE,$(patsubst mvps/%/README.adoc,%,$(wildcard mvps/*/README.adoc)))
MVPS := $(addprefix mvp-,$(MVP_DIRS))
# The other .adoc files beside an MVP's README (its mechanics, its notes) are
# built too, so that links between them work in the HTML.
MVP_SUPPLEMENT_SRCS := $(filter-out %/README.adoc mvps/TEMPLATE/%,$(wildcard mvps/*/*.adoc))
MVP_SUPPLEMENTS := $(addprefix mvp-,$(subst /,-,$(patsubst mvps/%.adoc,%,$(MVP_SUPPLEMENT_SRCS))))

# The reviewed documents. A failure here fails the build.
TREE_DOCS := tenets guidelines $(REPO_DOCS) decisions-guide architecture $(DIMENSIONS) $(SUPPLEMENTS) $(MANAGEMENT) decisions $(DECISIONS) mvps $(MVPS) $(MVP_SUPPLEMENTS)

.DEFAULT_GOAL := html
export BUILD TEMPLATE PDF_ENGINE ADOC_ATTRS HTML_ATTRS PANDOC_FLAGS BIB_FILES

.PHONY: all html pdf tex contrib list new check reuse clean help

$(BUILD)/xml $(BUILD)/tex $(BUILD)/pdf:
	@mkdir -p $@

# ------------------------------------------------------------------ factory

# The way up from a source file's directory to the root: ../../ for
# architecture/identity/README.adoc, nothing for TENETS.adoc.
cssroot = $(subst $(eval) ,,$(foreach _,$(filter-out .,$(subst /, ,$(patsubst %/,%,$(dir $(1))))),../))

$(BUILD)/html/%.css: templates/html/%.css
	@mkdir -p $(@D)
	cp $< $@

# The site's front page is the repository README.
$(BUILD)/html/index.html: README.adoc templates/html/docinfo.html | $(PAPER_CSS)
	@mkdir -p $(@D)
	asciidoctor $(HTML_ATTRS) -a cssroot= $(STRICT) -o $@ $<

# $(1) document name   $(2) main source   $(3) directory whose files it depends on
#
# HTML mirrors the source tree (build/html/architecture/identity/README.html) so
# that links between documents keep working. PDF and LaTeX are flat and
# named after the document (build/pdf/identity.pdf).
define adoc_document
.PHONY: $(1) $(1)-html $(1)-tex $(1)-pdf
$(1): $(1)-html
$(1)-html: $(BUILD)/html/$(basename $(2)).html
$(1)-tex: $(BUILD)/tex/$(1).tex
$(1)-pdf: $(BUILD)/pdf/$(1).pdf
$(1)_SRCDIR := $(abspath $(dir $(2)))
$(1)_DEPS := $(if $(3),$(shell find $(3) -type f 2>/dev/null))

$(BUILD)/html/$(basename $(2)).html: $(2) $$($(1)_DEPS) templates/html/docinfo.html | $(PAPER_CSS)
	@mkdir -p $$(@D)
	asciidoctor $(HTML_ATTRS) -a cssroot=$(call cssroot,$(2)) $(STRICT) -o $$@ $$<

$(BUILD)/xml/$(1).xml: $(2) $$($(1)_DEPS) | $(BUILD)/xml
	asciidoctor $(ADOC_ATTRS) $(STRICT) -b docbook -o $$@ $$<

$(BUILD)/tex/$(1).tex: $(BUILD)/xml/$(1).xml $(TEMPLATE) $(BIB_FILES) scripts/cites_fix.py | $(BUILD)/tex
	pandoc $$< -f docbook -t latex --template=$(TEMPLATE) --resource-path=$(dir $(2)):. $(PANDOC_FLAGS) -o $$@
	python3 scripts/cites_fix.py $$@ $(BIB_FILES)
	@# LaTeX is compiled outside the repository. A chapter or MVP figure is named from the
	@# repository root, which the PDF rule puts on the search path.
	sed -E 's#\{(\.\./)+((architecture|mvps)/[^}]*/figures/)#{\2#g' $$@ > $$@.tmp && mv $$@.tmp $$@
endef

$(eval $(call adoc_document,tenets,TENETS.adoc,))
$(eval $(call adoc_document,guidelines,guidelines/README.adoc,guidelines))
$(foreach d,$(REPO_DOCS),$(eval $(call adoc_document,$(d),docs/$(d).adoc,)))
$(eval $(call adoc_document,decisions-guide,docs/decisions.adoc,))
$(eval $(call adoc_document,architecture,architecture/README.adoc,architecture))
$(foreach d,$(DIMENSIONS),$(eval $(call adoc_document,$(d),architecture/$(d)/README.adoc,architecture/$(d))))
$(foreach s,$(SUPPLEMENT_SRCS),$(eval $(call adoc_document,$(subst /,-,$(patsubst architecture/%.adoc,%,$(s))),$(s),)))
$(foreach m,$(MANAGEMENT),$(eval $(call adoc_document,$(m),management/$(patsubst management-%,%,$(m))/README.adoc,management/$(patsubst management-%,%,$(m)))))
$(eval $(call adoc_document,decisions,decisions/README.adoc,))
$(foreach s,$(DECISION_SRCS),$(eval $(call adoc_document,decision-$(basename $(notdir $(s))),$(s),)))
$(eval $(call adoc_document,mvps,mvps/README.adoc,))
$(foreach m,$(MVP_DIRS),$(eval $(call adoc_document,mvp-$(m),mvps/$(m)/README.adoc,mvps/$(m))))
$(foreach s,$(MVP_SUPPLEMENT_SRCS),$(eval $(call adoc_document,mvp-$(subst /,-,$(patsubst mvps/%.adoc,%,$(s))),$(s),)))

# ---------------------------------------------------------------------- PDF

# LaTeX writes a pile of intermediate files (.aux, .log, .bbl, ...). It is
# compiled in a temporary directory outside the repository, which is removed
# afterwards; only the PDF is kept. On failure the end of the log is shown.
$(BUILD)/pdf/%.pdf: $(BUILD)/tex/%.tex $(BIB_FILES) | $(BUILD)/pdf
	@work=$$(mktemp -d) && trap 'rm -rf "$$work"' EXIT && \
	cp $< $(BIB_FILES) "$$work"/ && \
	if [ "$(PDF_ENGINE)" = tectonic ]; then \
		tectonic -Z "search-path=$($*_SRCDIR)" -Z "search-path=$(CURDIR)" --outdir="$$work" "$$work/$*.tex" >"$$work/build.out" 2>&1; \
	else \
		(cd "$$work" && TEXINPUTS="$(CURDIR):$($*_SRCDIR):$$TEXINPUTS" \
			latexmk -pdf -quiet -interaction=nonstopmode -halt-on-error $*.tex >build.out 2>&1); \
	fi || { echo "LaTeX failed for $*:"; tail -n 25 "$$work/$*.log" 2>/dev/null || tail -n 25 "$$work/build.out"; exit 1; } && \
	cp "$$work/$*.pdf" $@ && echo "built $@"

# --------------------------------------------------------------- aggregates

html: $(addsuffix -html,$(TREE_DOCS)) $(BUILD)/html/index.html
	@$(MAKE) --no-print-directory contrib FORMAT=html

pdf: $(addsuffix -pdf,$(TREE_DOCS))
	@$(MAKE) --no-print-directory contrib FORMAT=pdf

tex: $(addsuffix -tex,$(TREE_DOCS))

all: html pdf

# contrib/ is built by a script, one note at a time and on a best-effort
# basis: a note that fails is reported and skipped, never failing the build.
# The index of notes is taken from the git history.
contrib:
	@scripts/contrib_build.sh $(FORMAT)
	@mkdir -p $(BUILD)/html/contrib
	@python3 scripts/contrib_index.py contrib | asciidoctor $(HTML_ATTRS) -a cssroot=../ -o $(BUILD)/html/contrib/index.html -

# ------------------------------------------------------------------ helpers

list:
	@echo "Reviewed documents:"; for d in $(TREE_DOCS); do echo "  $$d"; done
	@echo "Notes in contrib/ (built by: make contrib):"
	@find contrib -maxdepth 1 -type f \( -name '*.adoc' -o -name '*.md' \) ! -name 'README.*' | sort | sed 's/^/  /'

# make new TITLE="My idea"   ->   contrib/my-idea.adoc
new:
	@if [ -z "$(TITLE)" ]; then echo 'usage: make new TITLE="My idea"'; exit 1; fi
	@slug=$$(echo "$(TITLE)" | tr '[:upper:]' '[:lower:]' | sed -E 's/[^a-z0-9]+/-/g; s/^-+|-+$$//g'); \
	file="contrib/$$slug.adoc"; \
	if [ -e "$$file" ]; then echo "$$file already exists"; exit 1; fi; \
	printf '= %s\n%s\n\nWrite here.\n' "$(TITLE)" "$$(git config user.name)" > "$$file"; \
	echo "created $$file"

check:
	ruff check scripts
	ruff format --check scripts
	python3 scripts/style_check.py scripts
	python3 -m doctest scripts/cites_fix.py scripts/contrib_index.py

# Every file is covered by REUSE.toml; the licence texts are in LICENSES/.
reuse:
	reuse lint

clean:
	rm -rf $(BUILD)

help:
	@echo "Build (output in $(BUILD)/<format>/; HTML mirrors the source tree):"
	@echo "  make                 HTML for reviewed documents and renderable notes"
	@echo "  make tex             LaTeX for reviewed documents in $(BUILD)/tex/"
	@echo "  make pdf             PDF for reviewed documents and renderable notes"
	@echo "  make all             HTML and PDF"
	@echo "  make NAME            HTML for one document     (see: make list)"
	@echo "  make NAME-pdf        PDF for one document      (also -tex)"
	@echo "  make contrib         notes in contrib/, best effort, plus their index"
	@echo "Other:"
	@echo "  make list            documents the build has found"
	@echo "  make new TITLE=\"..\"  start a note in contrib/"
	@echo "  make check           lint and test the scripts"
	@echo "  make reuse           check licensing metadata (needs reuse)"
	@echo "  make clean           remove $(BUILD)/"
	@echo "Variables:"
	@echo "  PDF_ENGINE=tectonic|latexmk   (current: $(PDF_ENGINE))"
