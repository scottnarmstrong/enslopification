#!/usr/bin/env bash
# Smoke test for skills/honest-publication: check_correspondence.py on a tiny synthetic graph, table, TeX source and
# Lean repository; the assets exist; a vocabulary check of the skill's text.
# Usage: tests/smoke_honest-publication.sh      (exit 0 = all passed)
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SK="$ROOT/skills/honest-publication"
C="$SK/scripts/check_correspondence.py"
T="$(mktemp -d)"
trap 'rm -rf "$T"' EXIT
PY=(python3 -I)

fail() { echo "FAIL: $*" >&2; exit 1; }
ok() { echo "ok: $*"; }
expect_rc() {
  local want="$1" desc="$2"; shift 2
  local rc=0
  "$@" > "$T/out" 2>&1 || rc=$?
  if [ "$rc" -ne "$want" ]; then cat "$T/out" >&2; fail "$desc: exit $rc, expected $want"; fi
  ok "$desc (exit $rc)"
}
has() { grep -qF -- "$1" "$T/out" || { cat "$T/out" >&2; fail "output lacks: $1"; }; }

expect_rc 0 "check_correspondence.py --help" "${PY[@]}" "$C" --help

# --- a tiny Lean repository with two files, committed (in the temporary directory only)
mkdir -p "$T/lean"
for i in $(seq 1 30); do echo "-- line $i"; done > "$T/lean/A.lean"
for i in $(seq 1 10); do echo "-- line $i"; done > "$T/lean/B.lean"
git -C "$T/lean" -c init.defaultBranch=main init -q
git -C "$T/lean" add A.lean B.lean
git -C "$T/lean" -c user.name=smoke -c user.email=smoke@example.invalid -c commit.gpgsign=false \
  -c core.hooksPath=/dev/null commit -q -m "synthetic source"
PIN="$(git -C "$T/lean" rev-parse HEAD)"

# --- a graph: nodes(name, used, path, line); Dup.decl has two rows, one used
"${PY[@]}" - "$T/graph.sqlite" <<'PYEOF'
import sqlite3, sys
con = sqlite3.connect(sys.argv[1])
con.execute("CREATE TABLE nodes(name TEXT, used INT, path TEXT, line INT)")
con.executemany("INSERT INTO nodes VALUES (?,?,?,?)", [
    ("Good.decl", 1, "A.lean", 10), ("Unused.decl", 0, "A.lean", 20),
    ("Dup.decl", 0, "B.lean", 5), ("Dup.decl", 1, "B.lean", 5)])
con.commit()
PYEOF

# --- TeX: two numbered environments, an unnumbered one, a display, a commented-out label
mkdir -p "$T/tex"
cat > "$T/tex/main.tex" <<'TEXEOF'
\newtheorem{theorem}{Theorem}
\newtheorem{lemma}[theorem]{Lemma}
\newtheorem*{remark*}{Remark}
\begin{theorem}[Main]\label{thm:main} For every $x$ there is $y>x$. \end{theorem}
\begin{lemma}\label{lem:a} A bound. \end{lemma}
\begin{lemma}\label{lem:b} Another bound. \end{lemma}
\begin{remark*}\label{rem:u} Unnumbered. \end{remark*}
% \begin{lemma}\label{lem:ghost} commented out \end{lemma}
\begin{equation}\label{eq:one} 1 = 1 \end{equation}
TEXEOF

tab() { local IFS=$'\t'; echo "$*"; }
HEADER="$(tab label kind 'Lean declarations used=1' relation 'file:line')"

# --- a good table
{ echo "# commit: $PIN"
  echo "$HEADER"
  tab thm:main theorem Good.decl DIRECT A.lean:10
  tab lem:a lemma 'Dup.decl; Real.exp_le_exp (Mathlib)' WEAKENING B.lean:5
  tab lem:b lemma '—' NONE main.tex:6
} > "$T/good.tsv"
expect_rc 0 "a good table" "${PY[@]}" "$C" "$T/good.tsv" --db "$T/graph.sqlite" --tex "$T/tex" --commit "${PIN:0:7}"
has "3 rows, 3 name references (2 distinct project names, 1 external); all 2 in the closure"
has "3 of 3 statement labels covered"
expect_rc 0 "files and lines at the pin" "${PY[@]}" "$C" "$T/good.tsv" --db "$T/graph.sqlite" --lean-repo "$T/lean"
expect_rc 0 "graph locations agree" "${PY[@]}" "$C" "$T/good.tsv" --db "$T/graph.sqlite" --check-graph-locations
expect_rc 1 "another expected pin" "${PY[@]}" "$C" "$T/good.tsv" --db "$T/graph.sqlite" --commit 0123456
has "PIN-MISMATCH"
expect_rc 1 "displays required too" "${PY[@]}" "$C" "$T/good.tsv" --db "$T/graph.sqlite" --tex "$T/tex" --displays
has "NOT-IN-TABLE eq:one"
expect_rc 0 "a display exempted by pattern" "${PY[@]}" "$C" "$T/good.tsv" --db "$T/graph.sqlite" --tex "$T/tex" \
  --displays --exclude-label '^eq:'

# --- a bad table: no pin, an unused name, a missing name, a bad relation, a label not in the TeX, lem:b missing
{ echo "$HEADER"
  tab thm:main theorem Unused.decl DIRECT A.lean:20
  tab lem:a lemma Missing.decl COMPOSITION A.lean:1
  tab lem:zzz lemma Good.decl GUESS A.lean:10
} > "$T/bad.tsv"
expect_rc 1 "a bad table" "${PY[@]}" "$C" "$T/bad.tsv" --db "$T/graph.sqlite" --tex "$T/tex"
for tag in "NO-PIN" "UNUSED Unused.decl" "NOT-IN-GRAPH Missing.decl" "BAD-RELATION 'GUESS'" \
           "LABEL-NOT-IN-TEX lem:zzz" "NOT-IN-TABLE lem:b"; do has "$tag"; done
ok "every failure of the bad table reported"

# --- stale locations: a line outside a file, a moved declaration, a link pinned elsewhere
{ echo "# commit: $PIN"
  echo "$HEADER"
  tab thm:main theorem Good.decl DIRECT A.lean:11
  tab lem:a lemma Dup.decl DIRECT B.lean:99
  tab lem:b lemma Good.decl CITED "https://example.org/x/y/blob/0123456789abcdef0123456789abcdef01234567/A.lean#L10"
} > "$T/stale.tsv"
expect_rc 1 "stale locations" "${PY[@]}" "$C" "$T/stale.tsv" --db "$T/graph.sqlite" --lean-repo "$T/lean" \
  --check-graph-locations
has "STALE-LOCATION Good.decl"
has "BAD-LOCATION B.lean:99-99"
has "PIN-MISMATCH link to A.lean"

# --- chain status (an optional column) and the SHARPER relation (routes L, LS)
CH="$(tab label kind 'Lean declarations used=1' relation chain 'file:line')"
{ echo "# commit: $PIN"
  echo "$CH"
  tab thm:main theorem Good.decl DIRECT on-chain A.lean:10
  tab lem:a lemma 'Dup.decl; Real.exp_le_exp (Mathlib)' SHARPER on-chain B.lean:5
  tab lem:b lemma '—' NONE - main.tex:6
} > "$T/chain-good.tsv"
expect_rc 0 "chain column: on-chain, no chain value on a row without a declaration, a SHARPER row" "${PY[@]}" "$C" "$T/chain-good.tsv" --db "$T/graph.sqlite" \
  --tex "$T/tex" --chain-allowed on-chain,paper-only --tally
has "relations: DIRECT 1, NONE 1, SHARPER 1"
has "chain: (empty) 1, on-chain 2"
{ echo "# commit: $PIN"
  echo "$CH"
  tab thm:main theorem Good.decl DIRECT on-chain A.lean:10
  tab lem:a lemma Unused.decl DIRECT dead A.lean:20
} > "$T/chain-dead.tsv"
expect_rc 0 "chain column: a dead row is not reported as UNUSED by default" "${PY[@]}" "$C" "$T/chain-dead.tsv" --db "$T/graph.sqlite"
expect_rc 1 "chain column: a published table admits no dead row" "${PY[@]}" "$C" "$T/chain-dead.tsv" --db "$T/graph.sqlite" \
  --chain-allowed on-chain,paper-only
has "BAD-CHAIN 'dead' for lem:a"
{ echo "# commit: $PIN"
  echo "$CH"
  tab thm:main theorem Unused.decl DIRECT on-chain A.lean:20
  tab lem:a lemma Good.decl DIRECT dead A.lean:10
  tab lem:b lemma Good.decl DIRECT paper-only A.lean:10
  tab lem:c lemma '—' NONE on-chain main.tex:6
  tab lem:d lemma '—' NONE maybe main.tex:6
} > "$T/chain-bad.tsv"
expect_rc 1 "chain column: statuses that disagree with the graph" "${PY[@]}" "$C" "$T/chain-bad.tsv" --db "$T/graph.sqlite"
has "CHAIN-MISMATCH thm:main (line 3) is on-chain but lists a declaration outside the closure"
has "CHAIN-MISMATCH lem:a (line 4) is dead but lists no declaration outside the closure"
has "CHAIN-MISMATCH lem:b (line 5) is paper-only but lists no declaration outside the closure"
has "CHAIN-MISMATCH lem:c (line 6) is on-chain but lists no declaration"
has "BAD-CHAIN 'maybe' for lem:d"
has "UNUSED Unused.decl"
{ echo "# commit: $PIN"
  echo "$HEADER"
  tab thm:main theorem Good.decl SHARPER A.lean:10
  tab lem:a lemma '—' SHARPER B.lean:5
} > "$T/sharper.tsv"
expect_rc 1 "SHARPER needs a declaration, like the other relations that name one" "${PY[@]}" "$C" "$T/sharper.tsv" --db "$T/graph.sqlite"
has "NO-NAMES lem:a"
grep -q '`SHARPER`' "$SK/references/correspondence-and-statement.md" || fail "SHARPER is not defined"
grep -q 'association is not equivalence' "$SK/assets/correspondence.template.tsv" || fail "the template header lacks the association note"
grep -q 'association is not equivalence' "$SK/references/correspondence-and-statement.md" || fail "the reference lacks the association note"
ok "SHARPER and the association note are documented"

# --- support per claim (routes LS) and the chain status of declarations; a graph with the decl_status table
"${PY[@]}" - "$T/graph2.sqlite" <<'PYEOF'
import sqlite3, sys
con = sqlite3.connect(sys.argv[1])
con.execute("CREATE TABLE nodes(name TEXT, used INT, path TEXT, line INT)")
con.executemany("INSERT INTO nodes VALUES (?,?,?,?)", [
    ("Good.decl", 1, "A.lean", 10), ("Unused.decl", 0, "A.lean", 20), ("Dead.decl", 0, "A.lean", 25),
    ("Dup.decl", 1, "B.lean", 5), ("Sorry.decl", 0, "A.lean", 30)])
con.execute("CREATE TABLE decl_status(name TEXT PRIMARY KEY, status TEXT, unproved INTEGER)")
con.executemany("INSERT INTO decl_status VALUES (?,?,?)", [
    ("Good.decl", "chain", 0), ("Dup.decl", "chain", 0), ("Unused.decl", "paper-only", 0), ("Dead.decl", "dead", 0),
    ("Sorry.decl", "paper-only", 1)])
con.commit()
PYEOF
SH="$(tab label kind 'Lean declarations used=1' relation support chain 'file:line')"
{ echo "# commit: $PIN"
  echo "$SH"
  tab thm:main theorem Good.decl DIRECT lean on-chain A.lean:10
  tab lem:a lemma 'Dup.decl; Real.exp_le_exp (Mathlib)' SHARPER both on-chain B.lean:5
  tab lem:b lemma '—' NONE audited - main.tex:6
} > "$T/support-good.tsv"
expect_rc 0 "support: a formal estimate and an audited sharper bound (SHARPER, both); an audited row" \
  "${PY[@]}" "$C" "$T/support-good.tsv" --db "$T/graph2.sqlite" --require-support --tally
has "support: audited 1, both 1, lean 1"
# a table without a support column keeps its paper-only and dead rows (route L)
SHC="$(tab label kind 'Lean declarations used=1' relation chain 'file:line')"
{ echo "# commit: $PIN"
  echo "$SHC"
  tab lem:c lemma Unused.decl DIRECT paper-only A.lean:20
  tab lem:d lemma Dead.decl CITED dead A.lean:25
} > "$T/chain-only.tsv"
expect_rc 0 "chain: paper-only and dead rows in a table without a support column" \
  "${PY[@]}" "$C" "$T/chain-only.tsv" --db "$T/graph2.sqlite"
{ echo "# commit: $PIN"
  echo "$SH"
  tab thm:main theorem Good.decl SHARPER lean on-chain A.lean:10
  tab lem:a lemma Good.decl DIRECT audited on-chain A.lean:10
  tab lem:b lemma '—' NONE lean - main.tex:6
  tab lem:c lemma Good.decl DIRECT checked on-chain A.lean:10
  tab lem:d lemma Good.decl DIRECT '' on-chain A.lean:10
  tab lem:e lemma Dead.decl DIRECT lean paper-only A.lean:25
  tab lem:f lemma Good.decl DIRECT lean paper-only A.lean:10
} > "$T/support-bad.tsv"
expect_rc 1 "support: values that disagree with the names, the relation or the graph" "${PY[@]}" "$C" "$T/support-bad.tsv" \
  --db "$T/graph2.sqlite"
has "SUPPORT-MISMATCH thm:main (line 3) is SHARPER but its support is lean, not both"
has "SUPPORT-MISMATCH lem:a (line 4) is audited but lists a declaration"
has "SUPPORT-MISMATCH lem:b (line 5) has support lean but lists no declaration"
has "BAD-SUPPORT 'checked' for lem:c"
has "BAD-SUPPORT (empty) for lem:d"
has "SUPPORT-MISMATCH lem:e (line 8) has support lean but its chain is paper-only"
has "SUPPORT-MISMATCH lem:f (line 9) has support lean but its chain is paper-only"
has "CHAIN-MISMATCH lem:e (line 8) is paper-only but decl_status gives dead for Dead.decl"
has "CHAIN-MISMATCH lem:f (line 9) is paper-only but lists no declaration outside the closure"
# --require-support: a NONE row without a support value fails too (a NONE row is audited)
{ echo "# commit: $PIN"
  echo "$SH"
  tab lem:n lemma '—' NONE '' - main.tex:6
} > "$T/support-none.tsv"
expect_rc 0 "support: a blank NONE row passes without --require-support" "${PY[@]}" "$C" "$T/support-none.tsv" --db "$T/graph2.sqlite"
expect_rc 1 "support: --require-support fails a blank NONE row" "${PY[@]}" "$C" "$T/support-none.tsv" --db "$T/graph2.sqlite" --require-support
has "BAD-SUPPORT (empty) for lem:n"
{ echo "# commit: $PIN"
  echo "$SH"
  tab lem:s lemma Sorry.decl DIRECT lean paper-only A.lean:30
} > "$T/support-sorry.tsv"
expect_rc 1 "a facade declaration that reaches sorry is not cited as proved" "${PY[@]}" "$C" "$T/support-sorry.tsv" --db "$T/graph2.sqlite"
has "UNPROVED Sorry.decl (lem:s, line 3)"
expect_rc 1 "chain: paper-only cannot be told from dead without decl_status" "${PY[@]}" "$C" "$T/chain-only.tsv" \
  --db "$T/graph.sqlite"
has "CHAIN-UNVERIFIABLE lem:c"
expect_rc 1 "support: --require-support fails a table without the column" "${PY[@]}" "$C" "$T/good.tsv" --db "$T/graph.sqlite" \
  --require-support
has "NO-SUPPORT"

# --- usage and input errors
expect_rc 2 "a missing database" "${PY[@]}" "$C" "$T/good.tsv" --db "$T/none.sqlite"
expect_rc 2 "no --db" env -u ENSLOP_GRAPH_DB "${PY[@]}" "$C" "$T/good.tsv"
expect_rc 2 "a wrong graph table name" "${PY[@]}" "$C" "$T/good.tsv" --db "$T/graph.sqlite" --table decls
printf 'label\tkind\n' > "$T/nocols.tsv"
expect_rc 2 "a table without the needed columns" "${PY[@]}" "$C" "$T/nocols.tsv" --db "$T/graph.sqlite"

# --- relations as defined in correspondence-and-statement.md: CITED points to a declaration; a notes column is ignored
{ echo "# commit: $PIN"
  tab label kind 'Lean declarations used=1' relation 'file:line' notes
  tab thm:main theorem Good.decl DIRECT A.lean:10 ''
  tab lem:a lemma Dup.decl CITED B.lean:5 'standard result, bibliography key Key2020'
  tab lem:b lemma '—' CITED main.tex:6 'a pointer without a declaration'
} > "$T/cited.tsv"
expect_rc 1 "a CITED row without a declaration" "${PY[@]}" "$C" "$T/cited.tsv" --db "$T/graph.sqlite" --tex "$T/tex"
has "NO-NAMES"
expect_rc 0 "the same row allowed by an explicit --needs-names" "${PY[@]}" "$C" "$T/cited.tsv" --db "$T/graph.sqlite" \
  --tex "$T/tex" --needs-names DIRECT,WEAKENING,COMPOSITION
grep -q 'id="relations"' "$SK/references/correspondence-and-statement.md" || fail "the relations table has no anchor"
for r in DIRECT WEAKENING COMPOSITION CITED NONE; do
  grep -q "^| \`$r\` |" "$SK/references/correspondence-and-statement.md" || fail "relation $r is not defined"
done
ok "the five relations are defined once, in correspondence-and-statement.md"

# --- assets present
for f in disclosure-wordings.md status-table.template.md faq-evidence-table.template.md statement-page.template.md \
         changelog-entry.template.md prepublication-checklist.md correspondence.template.tsv public-readme.template.md \
         credit-log.template.tsv; do
  [ -s "$SK/assets/$f" ] || fail "missing asset $f"
done
[ -s "$SK/references/provenance-and-credit.md" ] || fail "missing the provenance-and-credit reference"
ok "all assets present"
# the disclosure wordings cover the three routes, and the route L provenance region has the shape the trace gate allows
for h in '## 1. Route L' '## 2. Route S' '## 3. Route LS'; do
  grep -qF "$h" "$SK/assets/disclosure-wordings.md" || fail "disclosure wordings lack: $h"
done
awk '/^% BEGIN-DISCLOSURE/{p=1} p{print} /^% END-DISCLOSURE/{p=0}' "$SK/assets/disclosure-wordings.md" > "$T/region.tex"
[ -s "$T/region.tex" ] || fail "no provenance region in the disclosure wordings"
EXPO="$ROOT/skills/exposition-standards/scripts/check_vocabulary.py"
expect_rc 0 "the provenance region of the wordings has the permitted shape (two paragraphs, no environment)" \
  "${PY[@]}" "$EXPO" "$T/region.tex"
has "1 exception region(s), 0 region problem(s)"
# the correspondence template has the right columns and is refused until its pin is filled in
expect_rc 1 "the unfilled correspondence template" "${PY[@]}" "$C" "$SK/assets/correspondence.template.tsv" \
  --db "$T/graph.sqlite"
has "NO-PIN"

# --- vocabulary and privacy of the skill's text
BANNED='crucial|leverage|delve|robust|seamless|comprehensive|pivotal|intricate|nuanced|holistic|landscape|navigate|tapestry|underscore|unlock|showcase|harness|foster|paradigm|game-changer|cutting-edge|state-of-the-art|worth noting|in summary'
if grep -rniE "$BANNED" "$SK" --include='*.md' --include='*.yaml' --include='*.tsv'; then
  fail "banned or private words in the skill's text"
fi
ok "no banned or private words in the skill's text"

echo "smoke_honest-publication: all checks passed"
