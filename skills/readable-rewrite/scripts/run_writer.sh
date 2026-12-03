#!/usr/bin/env bash
# Usage: run_writer.sh [-h] <config.sh> <key> <account-command>
# Runs one section writer headless in $WORK/<key>/. With RESUME=1 in the environment, it continues an interrupted
# writer (quota limit, crash): the old logs move to logs/attempt-N/ and the brief tells the writer to read the notes
# and the partly rewritten files and go on. The config file sets:
#   WORK=/path/to/rollout          OLD=/path/to/old/paper (read-only; main tex, macros, bib, sections/)
#   FINAL=(/path/to/final/section.tex ...)   approved or pilot sections copied over the old ones (may be empty)
#   BRIEF=/path/to/BRIEF.md        PARTS=/path/to/dir with PART-I.md, PART-II.md, extra/<key>.md
#   SECTIONS=/path/to/sections.tsv (key <TAB> files (space-separated) <TAB> display name <TAB> I|II)
#   MODEL=<model>  EFFORT=xhigh    ADD_DIRS=(/dirs the writer may read)  BUILD=/path/to/build.sh
set -uo pipefail
if [[ "${1:-}" == "-h" || "${1:-}" == "--help" ]]; then sed -n '2,10p' "$0"; exit 0; fi
if [[ $# -lt 3 ]]; then sed -n '2,10p' "$0"; exit 2; fi
source "$1"; K=$2; ACC=$3
W=$WORK/$K
LINE=$(awk -F'\t' -v k="$K" '$1==k' "$SECTIONS"); [ -n "$LINE" ] || { echo "unknown key $K"; exit 2; }
FILES=$(echo "$LINE" | cut -f2); NAME=$(echo "$LINE" | cut -f3); PART=$(echo "$LINE" | cut -f4)
if [ ! -d "$W/paper" ]; then
  mkdir -p "$W/paper/sections" "$W/notes" "$W/logs"
  cp -r "$OLD"/. "$W/paper/"; chmod -R u+w "$W/paper"; rm -rf "$W/paper/build"
  for f in "${FINAL[@]}"; do cp "$f" "$W/paper/sections/"; done
  cp "$BUILD" "$W/paper/build.sh"; chmod -R u+w "$W/paper"
fi
python3 - "$BRIEF" "$PARTS" "$W" "$FILES" "$NAME" "$PART" "$K" > "$W/notes/BRIEF.md" <<'PY'
import sys, os
brief, parts, W, files, name, part, k = sys.argv[1:]
s = open(brief).read()
extra = os.path.join(parts, 'extra', k + '.md')
s = (s.replace('WORKDIR', W).replace('SECFILES', ', '.join(files.split())).replace('SECNAME', name)
      .replace('PART_RULES', open(os.path.join(parts, 'PART-' + part + '.md')).read().rstrip())
      .replace('SECTION_EXTRA', open(extra).read().rstrip() if os.path.exists(extra) else ''))
print(s)
PY
if [ "${RESUME:-0}" = 1 ]; then
  n=$(ls -d "$W"/logs/attempt-* 2>/dev/null | wc -l); mkdir -p "$W/logs/attempt-$n"
  mv "$W/logs/status" "$W/logs/out.md" "$W/logs/err" "$W/logs/attempt-$n/" 2>/dev/null
  cat >> "$W/notes/BRIEF.md" <<'RES'

## You are continuing an interrupted writer

A previous writer of this section stopped partway through. Read its notes (`notes/UNDERSTANDING.md`, `notes/PLAN.md`),
compare the section file(s) in your working copy with the old text, and continue from where it stopped. You may revise
anything it wrote; the brief above still applies in full.
RES
fi
ALLOW=(); for f in $FILES; do ALLOW+=("Edit(paper/sections/$f)"); done
DIRS=(); for d in "${ADD_DIRS[@]}"; do DIRS+=(--add-dir "$d"); done
cd "$W"
echo "start $(date -u +%FT%TZ) $ACC $MODEL $EFFORT" > logs/status
$ACC -p "$(cat notes/BRIEF.md)" --model "$MODEL" --effort "$EFFORT" --permission-mode dontAsk "${DIRS[@]}" \
  --allowedTools "Read" "Grep" "Glob" "${ALLOW[@]}" "Edit(notes/**)" \
  "Bash(bash paper/build.sh)" "Bash(bash $W/paper/build.sh)" \
  "Bash(pdftoppm:*)" "Bash(pdfinfo:*)" "Bash(pdftotext:*)" "Bash(grep:*)" "Bash(wc:*)" "Bash(diff:*)" "Bash(ls:*)" \
  --output-format text > logs/out.md 2> logs/err
rc=$?
echo "end $(date -u +%FT%TZ) rc=$rc" >> logs/status
exit $rc
