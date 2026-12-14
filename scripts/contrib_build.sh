#!/usr/bin/env bash
# Build every note in contrib/ on a best-effort basis.
#
# usage: contrib_build.sh html|pdf
#
# Each note is built on its own. A note that fails is reported and skipped,
# and the script still exits 0: contrib/ never fails the build. File names may
# contain spaces. The output keeps the full file name, extension included, so
# idea.md and idea.adoc do not collide: build/html/contrib/idea.md.html.
#
# Reads BUILD, TEMPLATE, PDF_ENGINE, ADOC_ATTRS, HTML_ATTRS, PANDOC_FLAGS and
# BIB_FILES from the environment; the Makefile exports them.

set -u

format="${1:-html}"
repo="$PWD"
build="${BUILD:-build}"
out="$build/$format/contrib"
# Intermediate files go to a temporary directory that is removed on exit.
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
mkdir -p "$out"

# word-split on purpose: these hold lists of flags and files
# shellcheck disable=SC2206
adoc_attrs=(${ADOC_ATTRS:-}) html_attrs=(${HTML_ATTRS:-}) pandoc_flags=(${PANDOC_FLAGS:-}) bib_files=(${BIB_FILES:-})

tex_make() {  # source, name, jobname -> $work/jobname.tex
    local src="$1" name="$2" job="$3"
    if [[ "$name" == *.md ]]; then
        pandoc "$src" -f markdown -t latex --template="$TEMPLATE" \
            --resource-path="contrib:." "${pandoc_flags[@]}" -o "$work/$job.tex" || return 1
    else
        asciidoctor "${adoc_attrs[@]}" --failure-level ERROR -b docbook -o "$work/$job.xml" "$src" || return 1
        pandoc "$work/$job.xml" -f docbook -t latex --template="$TEMPLATE" \
            --resource-path="contrib:." "${pandoc_flags[@]}" -o "$work/$job.tex" || return 1
    fi
    python3 scripts/cites_fix.py "$work/$job.tex" "${bib_files[@]}"
}

note_build() {  # source, name
    local src="$1" name="$2" job
    job="$(printf '%s' "$name" | tr -c 'A-Za-z0-9._-' '_')"
    case "$format:$name" in
        html:*.md)
            pandoc "$src" -f markdown -t html -s --math-method=mathjax --embed-resources \
                --resource-path="contrib:." --metadata pagetitle="$name" -o "$out/$name.html" ;;
        html:*)
            asciidoctor "${html_attrs[@]}" -a cssroot=../ --failure-level ERROR -o "$out/$name.html" "$src" ;;
        pdf:*)
            tex_make "$src" "$name" "$job" || return 1
            [[ ${#bib_files[@]} -gt 0 ]] && cp "${bib_files[@]}" "$work/"
            if [[ "${PDF_ENGINE:-latexmk}" == tectonic ]]; then
                tectonic -Z search-path="$repo/contrib" --outdir="$work" "$work/$job.tex" >/dev/null
            else
                (cd "$work" && TEXINPUTS="$repo/contrib:${TEXINPUTS:-}" \
                    latexmk -pdf -quiet -interaction=nonstopmode -halt-on-error "$job.tex" >/dev/null 2>&1)
            fi && cp "$work/$job.pdf" "$out/$name.pdf" ;;
        *)
            echo "contrib: unknown format: $format" >&2; return 1 ;;
    esac
}

built=0 failed=0
while IFS= read -r -d '' src; do
    name="$(basename "$src")"
    [[ "$name" == README.* ]] && continue
    if note_build "$src" "$name"; then
        built=$((built + 1))
    else
        echo "contrib: did not build ($format): $src" >&2
        failed=$((failed + 1))
    fi
done < <(find contrib -maxdepth 1 -type f \( -name '*.adoc' -o -name '*.md' \) -print0 | sort -z)

echo "contrib ($format): $built built, $failed failed (advisory)"
exit 0
