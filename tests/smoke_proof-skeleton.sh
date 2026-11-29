#!/usr/bin/env bash
# Smoke test of the proof-skeleton script on a small synthetic edge table.
# Usage: tests/smoke_proof-skeleton.sh   (exit 0 if every check passes)
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
S="$ROOT/skills/proof-skeleton/scripts"
PY="${ENSLOP_PYTHON:-python3}"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
pass=0

fail() { echo "FAIL: $*"; [ -f "$tmp/out" ] && sed 's/^/    /' "$tmp/out" | head -20; exit 1; }
expect() {
  local want="$1" what="$2"; shift 3
  set +e; "$@" > "$tmp/out" 2>&1; local rc=$?; set -e
  [ "$rc" -eq "$want" ] || fail "$what: exit $rc, expected $want"
  pass=$((pass + 1)); echo "ok: $what"
}
has() { grep -q -- "$1" "$tmp/out" || fail "output lacks '$1'"; }

expect 0 "statement_graph.py --help" -- "$PY" -I "$S/statement_graph.py" --help

# sections 08 and 09 cite each other (a cycle); 10 cites both; prose claims are unnumbered nodes
printf 'source\ttarget\tkind\tlocation\n08.1\t09.2\tcites\t08:10\n09.2\t08:44\tuses-unnumbered\t09:50\n10.1\t08.1\tcites\t10:5\n10.1\t09.2\tcites\t10:7\n10.1\t03.4\tcites\t10:9\n' > "$tmp/e.tsv"
expect 0 "statement_graph.py on a small table" -- "$PY" -I "$S/statement_graph.py" "$tmp/e.tsv" --section-regex '^(\d+)[.:]' --numbered '^\d+\.\d+$'
has "08 <-> 09"; has "numbered statements: 4 of 5"; has "most-citing sections: 10 (3)"
expect 1 "statement_graph.py --fail-on-cycle" -- "$PY" -I "$S/statement_graph.py" "$tmp/e.tsv" --section-regex '^(\d+)[.:]' --fail-on-cycle
printf 'source\ttarget\n' > "$tmp/empty.tsv"
expect 2 "statement_graph.py on an empty table" -- "$PY" -I "$S/statement_graph.py" "$tmp/empty.tsv" --section-regex '^(\d+)'

# tex_refs.py: two sections; the proof of lem:a (section 01) cites thm:b (02), which cites eq:1 (01): a cycle
mkdir -p "$tmp/tex"
printf '\\begin{lemma}\\label{lem:a} X \\end{lemma}\n\\begin{proof} By \\cref{thm:b,eq:1}. %% \\ref{gone}\n\\end{proof}\n\\begin{equation}\\label{eq:1} y \\end{equation}\n' > "$tmp/tex/01-one.tex"
printf 'See \\ref{lem:a}.\n\\begin{theorem}\\label{thm:b} Z \\end{theorem}\n\\begin{proof} Use \\eqref{eq:1} and \\ref{nowhere}. \\end{proof}\n' > "$tmp/tex/02-two.tex"
expect 0 "tex_refs.py on two sections" -- "$PY" -I "$S/tex_refs.py" "$tmp/tex/01-one.tex" "$tmp/tex/02-two.tex" --edges "$tmp/te.tsv" --sections "$tmp/ts.tsv"
has "1 referenced label(s) defined in no file: nowhere"
grep -q $'^lem:a\tthm:b\tcites\t01-one.tex:2$' "$tmp/te.tsv" || fail "edge lem:a -> thm:b missing"
grep -q $'^02-two:prose\tlem:a' "$tmp/te.tsv" || fail "prose edge missing"
grep -q 'gone' "$tmp/te.tsv" && fail "a commented reference was extracted"
expect 0 "statement_graph.py on the tex edges" -- "$PY" -I "$S/statement_graph.py" "$tmp/te.tsv" --sections "$tmp/ts.tsv"
has "01-one <-> 02-two"
# after a closed proof a pointer belongs to the section's prose; a reader's table joins on labels and <file>:L<line>
printf '\\begin{lemma}\\label{lem:c} W \\end{lemma}\n\\begin{proof} Direct. \\end{proof} Compare \\ref{thm:b}.\n\\begin{remark}\\label{rem:u} uncited \\end{remark}\n' > "$tmp/tex/03-three.tex"
expect 0 "tex_refs.py: pointer after a proof" -- "$PY" -I "$S/tex_refs.py" "$tmp/tex/01-one.tex" "$tmp/tex/02-two.tex" "$tmp/tex/03-three.tex" --edges "$tmp/te.tsv" --sections "$tmp/ts.tsv"
grep -q $'^03-three:prose\tthm:b' "$tmp/te.tsv" || fail "a pointer after a closed proof was given to the lemma"
printf 'source\ttarget\tkind\tlocation\nlem:a\tthm:b\tcites\t01-one.tex:2\nthm:b\t02-two:L3\tuses-unnumbered\t02-two.tex:3\nlem:c\tBook\texternal\t03-three.tex:2\n' > "$tmp/reader.tsv"
expect 0 "statement_graph.py merges, dedupes, counts uncited labels" -- "$PY" -I "$S/statement_graph.py" "$tmp/te.tsv" "$tmp/reader.tsv" --sections "$tmp/ts.tsv" --section-regex '^([^:]+):L\d+$'
has "edges: 8 (9 rows)"; has "nodes without a section: 1 (first: nowhere)"
grep -Eq "^nodes: [0-9]+ " "$tmp/out" && grep -q "rem:u" "$tmp/ts.tsv" || fail "uncited label missing from the inventory"
printf 'source\ttarget\tkind\tlocation\nlem:a\tnowhere:Z\tcites\tx\n' > "$tmp/stray.tsv"
expect 1 "statement_graph.py --fail-on-unplaced" -- "$PY" -I "$S/statement_graph.py" "$tmp/stray.tsv" --sections "$tmp/ts.tsv" --fail-on-unplaced
printf 'source\ttarget\tkind\tlocation\n01.1\t02.1\tforward\tx\n01.1\t02.1\tcites\ty\n' > "$tmp/k1.tsv"
printf 'source\ttarget\tkind\tlocation\n01.1\t02.1\tcites\ty\n01.1\t02.1\tforward\tx\n' > "$tmp/k2.tsv"
expect 0 "statement_graph.py: kinds independent of row order" -- "$PY" -I "$S/statement_graph.py" "$tmp/k1.tsv" --section-regex '^(\d+)'
has "by kind: cites=1, forward=1"; has "edges: 1 (2 rows)"
expect 0 "statement_graph.py: reversed rows" -- "$PY" -I "$S/statement_graph.py" "$tmp/k2.tsv" --section-regex '^(\d+)'
has "by kind: cites=1, forward=1"
echo "smoke_proof-skeleton: $pass checks passed"
