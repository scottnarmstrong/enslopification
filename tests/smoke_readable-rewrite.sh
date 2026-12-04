#!/usr/bin/env bash
# Smoke test of the readable-rewrite scripts with a stand-in agent command (no model is called).
# Usage: tests/smoke_readable-rewrite.sh   (exit 0 if every check passes)
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
S="$ROOT/skills/readable-rewrite/scripts"
tmp="$(mktemp -d)"
trap 'chmod -R u+w "$tmp"; rm -rf "$tmp"' EXIT
pass=0
fail() { echo "FAIL: $*"; exit 1; }
ok() { pass=$((pass + 1)); echo "ok: $*"; }

# --- help and usage
for s in run_writer.sh wait_all.sh build.sh; do
  bash "$S/$s" -h > "$tmp/out" 2>&1 || fail "$s -h exited nonzero"
  grep -q 'Usage' "$tmp/out" || fail "$s -h prints no usage"
  ok "$s -h"
done
set +e; bash "$S/run_writer.sh" > /dev/null 2>&1; rc=$?; set -e
[ "$rc" -eq 2 ] || fail "run_writer.sh without arguments: exit $rc, expected 2"; ok "run_writer.sh usage error"

# --- a synthetic campaign
old="$tmp/old"; mkdir -p "$old/sections"
cat > "$old/main.tex" <<'EOF'
\documentclass{article}
\begin{document}
\input{sections/01-one}
\input{sections/02-two}
\end{document}
EOF
printf '\\section{One}\\label{s.one}\nOld text of section one.\n' > "$old/sections/01-one.tex"
printf '\\section{Two}\\label{s.two}\nOld text, citing Section~\\ref{s.one}.\n' > "$old/sections/02-two.tex"
chmod -R a-w "$old/sections"
mkdir -p "$tmp/final"; printf '\\section{One}\\label{s.one}\nFinal pilot text.\n' > "$tmp/final/01-one.tex"
parts="$tmp/parts"; mkdir -p "$parts/extra"
echo "## Part II rules" > "$parts/PART-II.md"; echo "## Notes for two" > "$parts/extra/k2.md"
printf 'k2\t02-two.tex\tSection 2 (Two)\tII\n' > "$tmp/sections.tsv"
cat > "$tmp/BRIEF.md" <<'EOF'
You rewrite SECNAME (`SECFILES`) in WORKDIR. \ref and \eqref stay intact.
PART_RULES
SECTION_EXTRA
EOF
cat > "$tmp/config.sh" <<EOF
WORK=$tmp/work; OLD=$old; FINAL=($tmp/final/01-one.tex); BRIEF=$tmp/BRIEF.md; PARTS=$parts
SECTIONS=$tmp/sections.tsv; MODEL=test; EFFORT=low; ADD_DIRS=($old); BUILD=$S/build.sh
EOF
# the stand-in agent: rewrites its section and writes a report, or fails like a quota limit
cat > "$tmp/fake-agent" <<'EOF'
#!/usr/bin/env bash
[ -n "${FAKE_FAIL:-}" ] && { echo "You've hit your limit"; exit 1; }
printf '\\section{Two}\\label{s.two}\nNew text, citing Section~\\ref{s.one}.\n' > paper/sections/02-two.tex
echo "# Report" > notes/REPORT.md
echo done
EOF
chmod +x "$tmp/fake-agent"

FAKE_FAIL=1 bash "$S/run_writer.sh" "$tmp/config.sh" k2 "$tmp/fake-agent" > /dev/null 2>&1 && fail "failing agent: exit 0"
W="$tmp/work/k2"
grep -q 'rc=1' "$W/logs/status" || fail "status of a failed writer lacks rc=1"; ok "failed writer recorded"
set +e; bash "$S/wait_all.sh" "$tmp/work" > "$tmp/out" 2>&1; rc=$?; set -e
[ "$rc" -eq 1 ] && grep -q FAILED "$tmp/out" || fail "wait_all.sh does not report the failure"; ok "wait_all.sh reports a failure"

RESUME=1 bash "$S/run_writer.sh" "$tmp/config.sh" k2 "$tmp/fake-agent" > /dev/null 2>&1 || fail "resumed writer failed"
[ -d "$W/logs/attempt-0" ] || fail "old logs not kept"; ok "resume keeps old logs"
grep -q 'continuing an interrupted writer' "$W/notes/BRIEF.md" || fail "resume note missing"; ok "resume note"
grep -q 'rc=0' "$W/logs/status" || fail "status lacks rc=0"; ok "writer recorded"
b="$W/notes/BRIEF.md"
grep -qE 'SECNAME|SECFILES|WORKDIR|PART_RULES|SECTION_EXTRA' "$b" && fail "placeholder left in the brief"
grep -q 'Section 2 (Two)' "$b" && grep -q '## Part II rules' "$b" && grep -q '## Notes for two' "$b" \
  || fail "brief not filled"
grep -q '\\ref and \\eqref' "$b" || fail "backslash sequences damaged in the brief"; ok "brief filled"
grep -q 'Final pilot text' "$W/paper/sections/01-one.tex" || fail "final section not copied"; ok "final sections copied"
grep -q 'New text' "$W/paper/sections/02-two.tex" || fail "agent did not write"; ok "section rewritten"
bash "$S/wait_all.sh" "$tmp/work" > "$tmp/out" 2>&1 || fail "wait_all.sh after success"; ok "wait_all.sh done"

# --- build summary (needs pdflatex)
if command -v pdflatex > /dev/null; then
  bash "$W/paper/build.sh" > "$tmp/out" 2>&1 || true
  grep -q '^errors: 0' "$tmp/out" || { cat "$tmp/out"; fail "build.sh: errors"; }
  grep -q 'Output written' "$tmp/out" || fail "build.sh: no output"
  ok "build.sh compiles and summarizes"
else
  echo "skip: build.sh (no pdflatex)"
fi
# --- measure_taste.py on a synthetic old and new text
m="$tmp/measure"; mkdir -p "$m/old" "$m/new"
{ printf 'Let $a\\coloneqq 1$ and $b\\coloneqq 2$.\n\n'
  printf 'Dense:'; for i in $(seq 1 16); do printf ' $x_%d$' "$i"; done; printf '.\n\n'
  printf '\\emph{Step 1: the key bound.} We recall $\\frac12$ and $C_1$, $C_2$.\n'
  printf '\\begin{equation}\\label{e.unused} y=\\frac{1}{2}\\end{equation}\n'
  printf '\\begin{equation}\\label{e.used} z=1\\end{equation}\nBy \\eqref{e.used}.\n'; } > "$m/old/a.tex"
printf 'Let $a=1$.\n\n\\emph{Step 1.} We show $\\nf12$.\n' > "$m/new/a.tex"
python3 "$S/measure_taste.py" --list "$m/old" > "$tmp/out" || fail "measure_taste.py failed"
grep -q '^| a.tex | 2 | 1 | 1 | 1 | 2 | 2 | 1 |$' "$tmp/out" || { cat "$tmp/out"; fail "measure_taste.py counts"; }
grep -q 'uncited: e.unused' "$tmp/out" || fail "uncited label not listed"
grep -q 'uncited: e.used$' "$tmp/out" && fail "a cited label was listed"
ok "measure_taste.py counts"
python3 "$S/measure_taste.py" --gate "$m/old" > /dev/null && fail "gate passed on the old text"
python3 "$S/measure_taste.py" --gate --base "$m/old" --pages 1 --base-pages 1 "$m/new" > "$tmp/out" \
  || { cat "$tmp/out"; fail "gate failed on the new text"; }
grep -q '| a.tex | 2 -> 0 |' "$tmp/out" && grep -q 'GATE PASSED' "$tmp/out" || { cat "$tmp/out"; fail "baseline table"; }
ok "measure_taste.py baseline and gate"
mkdir -p "$m/edge"
cat > "$m/edge/e.tex" <<'TEX'
Costs \$5 and \$6; see \autoref{key} and \cite[see {a key note}]{key}. Here \coloneqqname is a macro.
% a comment line, key
A table row\\[2pt] then $a$ and $b$.
\begin{align}
x &= 1 \label{e.cited} \\
y &= 2 \\
z &= 3 \notag
\end{align}
\begin{equation*} w = 4 \tag{T} \end{equation*}
By \eqref*{e.cited}.
TEX
python3 "$S/measure_taste.py" --list "$m/edge" > "$tmp/out" || fail "measure_taste.py on edge cases"
grep -q '^| e.tex | 0 | 0 | 0 | 0 | 0 | 1 | 2 |$' "$tmp/out" || { cat "$tmp/out"; fail "edge-case counts"; }
grep -q 'e.tex:1: words: Costs' "$tmp/out" && grep -q 'e.tex:6: uncited: (numbered, no label)' "$tmp/out" \
  && grep -q 'e.tex:9: uncited: (numbered, no label)' "$tmp/out" || { cat "$tmp/out"; fail "edge-case places"; }
ok "measure_taste.py masks comments, escapes and references; counts unlabelled numbered rows"

echo "smoke_readable-rewrite: $pass checks passed"
