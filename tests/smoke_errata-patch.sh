#!/usr/bin/env bash
# Smoke test of the errata-patch scripts on synthetic drafts (no model is called).
# Usage: tests/smoke_errata-patch.sh   (exit 0 if every check passes)
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
S="$ROOT/skills/errata-patch/scripts"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
pass=0
fail() { echo "FAIL: $*"; exit 1; }
ok() { pass=$((pass + 1)); echo "ok: $*"; }

for s in patch_diff.py apply_patches.py; do
  python3 "$S/$s" -h > "$tmp/out" 2>&1 || fail "$s -h exited nonzero"
  grep -q 'usage' "$tmp/out" || fail "$s -h prints no usage"
  ok "$s -h"
done

# --- a base draft and a report with three patches (one ambiguous, one for DEV-21 only)
base="$tmp/base"; mkdir -p "$base/sections"
printf 'Line one.\nThe constant depends on $d$.\nA routine check.\nA routine check.\nLast line.\n' > "$base/sections/01-a.tex"
printf 'Unchanged section.\n' > "$base/sections/02-b.tex"
cp -r "$base" "$tmp/new"
cat > "$tmp/G1-report.md" <<'R'
| ID | place | class | reason | words |
|---|---|---|---|---|

### sections/01-a.tex

```text
E-10 / F-10 - line 2
OLD:
The constant depends on $d$.
NEW:
The constant depends on $d$ and on the sample.
```

```text
DEV-2 - line 3
OLD:
A routine check.
NEW:
A changed check.
```

```text
DEV-21 - line 5
OLD:
Last line.
NEW:
Last line, adopted.
```
R
python3 "$S/apply_patches.py" "$tmp/new" "$tmp/G1-report.md" --only DEV-2 --dry > "$tmp/out" 2>&1 \
  && fail "an ambiguous OLD text was not reported"
grep -q 'OLD occurs 2 times' "$tmp/out" || fail "ambiguity message missing"
grep -q 'DEV-21' "$tmp/out" && fail "--only DEV-2 selected DEV-21"
ok "apply_patches refuses an ambiguous patch and matches IDs whole"
python3 "$S/apply_patches.py" "$tmp/new" "$tmp/G1-report.md" --skip DEV-2 > "$tmp/out" 2>&1 || fail "apply failed: $(cat "$tmp/out")"
grep -q 'and on the sample' "$tmp/new/sections/01-a.tex" || fail "E-10 not applied"
grep -q 'Last line, adopted' "$tmp/new/sections/01-a.tex" || fail "DEV-21 not applied"
grep -q 'A routine check' "$tmp/new/sections/01-a.tex" || fail "a skipped patch was applied"
grep -q '| E-10 / F-10 - line 2 | sections/01-a.tex | +4 words | G1-report.md |' "$tmp/new/PATCHLOG.md" \
  || { cat "$tmp/new/PATCHLOG.md"; fail "patch log row"; }
ok "apply_patches applies, skips and logs"

python3 "$S/patch_diff.py" measure "$base" "$tmp/new" > "$tmp/out" || fail "measure failed"
grep -q '2 of 6 old lines changed or deleted; 7 words added, 2 removed (2 files compared)' "$tmp/out" \
  || { cat "$tmp/out"; fail "measure totals"; }
grep -q '02-b.tex' "$tmp/out" && fail "an unchanged file is listed"
ok "patch_diff measure"

printf 'New first line.\nLine one.\nThe constant depends on $d$ and on the sample.\nA routine check.\nA routine check.\nLast line, adopted.\n' \
  > "$tmp/new/sections/01-a.tex"
python3 "$S/patch_diff.py" map "$base" "$tmp/new" sections/01-a.tex:1 sections/01-a.tex:2 sections/01-a.tex:3-4 \
  > "$tmp/out" || fail "map failed"
grep -qP '^sections/01-a.tex:1\tsections/01-a.tex:2$' "$tmp/out" || { cat "$tmp/out"; fail "map of an unchanged line"; }
grep -qP '^sections/01-a.tex:2\t~sections/01-a.tex:3$' "$tmp/out" || { cat "$tmp/out"; fail "map of a changed line"; }
grep -qP '^sections/01-a.tex:3-4\tsections/01-a.tex:4-5$' "$tmp/out" || { cat "$tmp/out"; fail "map of a range"; }
set +e; python3 "$S/patch_diff.py" map "$base" "$tmp/new" sections/none.tex:1 > /dev/null 2>&1; rc=$?; set -e
[ "$rc" -eq 1 ] || fail "missing file: exit $rc, expected 1"
ok "patch_diff map"
# --- apply_patches: refusals, all or nothing, line endings
h="$tmp/hard"; mkdir -p "$h/t/sections"
printf 'aaa\r\nkeep this\r\n' > "$h/t/sections/c.tex"
printf 'secret\n' > "$h/outside.tex"
F='```'
printf '### ../outside.tex\n\n%s\nE-1\nOLD:\nsecret\nNEW:\nchanged\n%s\n' "$F" "$F" > "$h/escape.md"
python3 "$S/apply_patches.py" "$h/t" "$h/escape.md" > "$tmp/out" 2>&1 && fail "a path outside TREE was accepted"
grep -q 'secret' "$h/outside.tex" || fail "a file outside TREE was changed"
printf '### sections/c.tex\n\n%s\nE-2\nOLD:\naa\nNEW:\nbb\n%s\n' "$F" "$F" > "$h/overlap.md"
python3 "$S/apply_patches.py" "$h/t" "$h/overlap.md" > "$tmp/out" 2>&1 && fail "overlapping occurrences were accepted"
grep -q 'OLD occurs 2 times' "$tmp/out" || { cat "$tmp/out"; fail "overlapping occurrences not counted"; }
python3 "$S/apply_patches.py" "$h/t" "$h/overlap.md" --only E-9 > "$tmp/out" 2>&1 && fail "an unknown --only ID was accepted"
printf '### sections/c.tex\n\n%s\nE-3\nOLD:\nkeep this\nNEW:\nkept, and\nmore\n%s\n\n### not a path.tex\n\n%s\nE-4\nOLD:\naaa\nNEW:\nccc\n%s\n' \
  "$F" "$F" "$F" "$F" > "$h/mixed.md"
python3 "$S/apply_patches.py" "$h/t" "$h/mixed.md" > "$tmp/out" 2>&1 && fail "a patch under a malformed heading was accepted"
grep -q 'keep this' "$h/t/sections/c.tex" || fail "a valid patch was written although another failed"
printf '### sections/c.tex\n\n%s\nE-3\nOLD:\nkeep this\nNEW:\nkept, and\nmore\n%s\n' "$F" "$F" > "$h/crlf.md"
python3 "$S/apply_patches.py" "$h/t" "$h/crlf.md" > "$tmp/out" 2>&1 || { cat "$tmp/out"; fail "CRLF patch failed"; }
[ "$(cat "$h/t/sections/c.tex")" = "$(printf 'aaa\r\nkept, and\r\nmore\r\n')" ] || fail "line endings not kept"
ok "apply_patches: path escape, overlaps, unknown IDs, all or nothing, CRLF"

echo "smoke_errata-patch: $pass checks passed"
