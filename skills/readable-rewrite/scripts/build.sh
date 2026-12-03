#!/usr/bin/env bash
# Usage: build.sh [path/to/main.tex]
# Copy it into the paper directory. Without an argument it compiles the .tex file there that has \documentclass.
# Compiles into build/ and prints errors, page count, undefined references and citations, overfull boxes over 10pt.
if [[ "${1:-}" == "-h" || "${1:-}" == "--help" ]]; then sed -n '2,4p' "$0"; exit 0; fi
if [ $# -ge 1 ]; then cd "$(dirname "$1")"; MAIN=$(basename "$1" .tex)
else cd "$(dirname "$0")"; MAIN=$(basename "$(grep -l '^\\documentclass' *.tex | head -1)" .tex); fi
mkdir -p build
pdflatex -interaction=nonstopmode -output-directory=build $MAIN.tex >/dev/null 2>&1
BIBINPUTS=. bibtex build/$MAIN >/dev/null 2>&1
pdflatex -interaction=nonstopmode -output-directory=build $MAIN.tex >/dev/null 2>&1
pdflatex -interaction=nonstopmode -output-directory=build $MAIN.tex >/dev/null 2>&1
L=build/$MAIN.log
echo "errors: $(grep -c '^!' $L)"; grep '^!' -A2 $L | head -20
grep -o 'Output written.*' $L
echo "undefined refs: $(grep -o "Reference \`[^']*'" $L | sort -u | tr '\n' ' ')"
echo "undefined cites: $(grep -o "Citation \`[^']*'" $L | sort -u | tr '\n' ' ')"
echo "overfull >10pt: $(grep -o 'Overfull \\hbox ([0-9.]*pt' $L | grep -o '[0-9.]*' | awk '$1>10' | wc -l)"
