#!/usr/bin/env bash
# Smoke test for enslopify: init_campaign.py --help, dry run, real runs for each route, idempotent rerun.
set -euo pipefail
S="$(cd "$(dirname "$0")/.." && pwd)/skills/enslopify/scripts"
T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT
python3 -I "$S/init_campaign.py" --help > /dev/null
python3 -I "$S/init_campaign.py" "$T/w" --route L --dry-run | grep -q 'would create: BRIEF.md'
[ ! -e "$T/w" ]
python3 -I "$S/init_campaign.py" "$T/w" --route L --title "Smoke" > /dev/null
grep -q '^# Brief: Smoke' "$T/w/BRIEF.md"
for d in spine prompts/superseded proposals reviews rollout correspondence snapshots; do [ -d "$T/w/$d" ]; done
[ -f "$T/w/spine/CLAUSE-MAP.tsv" ] && [ ! -e "$T/w/map" ]
python3 -I "$S/init_campaign.py" "$T/w" --route L | grep -q '0 created'
python3 -I "$S/init_campaign.py" "$T/s" --route S > /dev/null
[ -f "$T/s/map/TOY.md" ] && [ -f "$T/s/map/DEAD-ENDS.md" ] && [ -d "$T/s/map/dossiers" ] && [ ! -e "$T/s/correspondence" ]
grep -q '(route S)' "$T/s/README.md"
[ -f "$T/s/spine/GROUPS.tsv" ] && grep -q '^| contract' "$T/s/spine/CONTRACTS.md" && [ ! -e "$T/s/spine/CLAUSE-MAP.tsv" ]
grep -q '| support | provenance |' "$T/s/REGISTER.md"
python3 -I -c "import json,sys; v=json.load(open(sys.argv[1]))['vars']; assert v['clause_map'].endswith('GROUPS.tsv') and v['correspondence']==[] and 'audited' in v['route_note'] and '--manifest' in v['map_check_args'] and v['authority']=='{{route_note}}'" "$T/s/rollout/section-cycle.json"
python3 -I -c "import json,sys; v=json.load(open(sys.argv[1]))['vars']; assert v['clause_map'].endswith('CLAUSE-MAP.tsv')" "$T/w/rollout/section-cycle.json"
python3 -I "$S/init_campaign.py" "$T/ls" --route LS > /dev/null
[ -f "$T/ls/map/MAP.md" ] && [ -f "$T/ls/correspondence/correspondence.tsv" ]
echo "smoke_enslopify: ok"
