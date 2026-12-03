#!/usr/bin/env bash
# Usage: wait_all.sh <WORK>   Exit 0 when every <WORK>/*/logs/status has an "end" line; exit 1 as soon as one ends
# with a nonzero code. Run it in the background so the orchestrator is woken when the roll-out lands.
if [[ "${1:-}" == "-h" || "${1:-}" == "--help" ]]; then sed -n '2,3p' "$0"; exit 0; fi
if [[ $# -lt 1 ]]; then sed -n '2,3p' "$0"; exit 2; fi
WORK=$1
while true; do
  n=0; t=0; fail=""
  for s in "$WORK"/*/logs/status; do
    t=$((t+1))
    if grep -q '^end' "$s"; then n=$((n+1)); grep -q 'rc=0' "$s" || fail="$fail $s"; fi
  done
  [ -n "$fail" ] && { echo "FAILED:$fail"; exit 1; }
  [ "$t" -gt 0 ] && [ "$n" -eq "$t" ] && { echo "all $t done"; exit 0; }
  sleep 60
done
