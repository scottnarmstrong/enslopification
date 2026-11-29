#!/usr/bin/env bash
# Smoke test of the simplification-search script on two synthetic audits.
# Usage: tests/smoke_simplification-search.sh   (exit 0 if every check passes)
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
S="$ROOT/skills/simplification-search/scripts"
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

expect 0 "adopt.py --help" -- "$PY" -I "$S/adopt.py" --help

printf 'id\tverdict\tpages\tnote\nJ1-1\tCONFIRMED\t3\t\nJ1-2\tREFUTED\t0\t\nJ2-1\tCONFIRMED WITH REPAIR\t2\t\nJ2-2\tUNDECIDED\t0\t\n' > "$tmp/a.tsv"
{ echo "# Audit B"; echo "BEGIN VERDICTS"; printf 'id\tverdict\tpages\tnote\nJ1-1\tCONFIRMED WITH REPAIR\t2.5\t\nJ1-2\tREFUTED\t0\t\nJ2-1\tCONFIRMED\t2\t\nJ2-2\tCONFIRMED\t1\t\n'; echo "END VERDICTS"; } > "$tmp/b.md"
expect 0 "adopt.py: repairs are reconciled, not adopted" -- "$PY" -I "$S/adopt.py" "$tmp/a.tsv" "$tmp/b.md" --round 3
has "0 adopted (0 pp), 2 to reconcile"; has "J2-2	\[UNDECIDED / CONFIRMED\]"; has "REFUTED (ledger and dead-ends catalog): J1-2"
expect 0 "adopt.py --accept after reconciling" -- "$PY" -I "$S/adopt.py" "$tmp/a.tsv" "$tmp/b.md" --round 3 --accept J1-1,J2-1 --estimate 100 --history "$tmp/y.tsv"
has "J1-1	2.5 pp"; has "2 adopted (4.5 pp)"; grep -q "STOP" "$tmp/out" && fail "a first round must not be a stop candidate"
printf 'id\tverdict\tpages\tnote\nP1\tPARTIAL\t2\tfirst half only\n' > "$tmp/pa.tsv"
printf 'id\tverdict\tpages\tnote\nP1\tPARTIAL\t2\tsecond half only\n' > "$tmp/pb.tsv"
expect 0 "adopt.py: two partials on different halves are not adopted" -- "$PY" -I "$S/adopt.py" "$tmp/pa.tsv" "$tmp/pb.tsv"
has "0 adopted"; has "A: first half only"; has "B: second half only"
expect 2 "adopt.py --accept of a confirmed id" -- "$PY" -I "$S/adopt.py" "$tmp/a.tsv" "$tmp/b.md" --accept J1-2
printf 'id\tverdict\tpages\nX\tCONFIRMED\t1\nX\tREFUTED\t0\n' > "$tmp/dup.tsv"
expect 2 "adopt.py: duplicate id" -- "$PY" -I "$S/adopt.py" "$tmp/dup.tsv" "$tmp/pa.tsv"
printf 'id\tverdict\tpages\nX\tCONFIRMED\t-3\n' > "$tmp/neg.tsv"
printf 'id\tverdict\tpages\nX\tCONFIRMED\t\n' > "$tmp/blank.tsv"
expect 2 "adopt.py: blank pages" -- "$PY" -I "$S/adopt.py" "$tmp/blank.tsv" "$tmp/pa.tsv"
expect 2 "adopt.py: negative pages" -- "$PY" -I "$S/adopt.py" "$tmp/neg.tsv" "$tmp/pa.tsv"
expect 0 "adopt.py second round (small yield)" -- "$PY" -I "$S/adopt.py" "$tmp/a.tsv" "$tmp/a.tsv" --round 4 --estimate 95.5 --history "$tmp/y.tsv" --stop-fraction 0.06
has "recommendation: STOP CANDIDATE"
printf 'nothing here\n' > "$tmp/bad.md"
expect 2 "adopt.py without a table" -- "$PY" -I "$S/adopt.py" "$tmp/bad.md" "$tmp/a.tsv"

echo "smoke_simplification-search: $pass checks passed"
