#!/usr/bin/env python3
"""Create the private working tree of an enslopification campaign, for route L, S or LS.

Creates the directories and template files listed in enslopify/references/phases.md ("The working repository").
Every route gets BRIEF.md, statement.md, STYLE.md, DETAIL-STANDARD.md, NOTATION.md, TERMINOLOGY.tsv, MORNING.md,
REGISTER.md, DISCLOSURE.md, spine/ (SPINE-NATURAL.md, DRIFT-LOG.md), prompts/, proposals/, reviews/, rollout/.
Routes S and LS add map/ (TOY.md, MAP.md, NEW-MATH.md, DEAD-ENDS.md, dossiers/) and search/ (proof-skeleton,
simplification-search). Routes L and LS add spine/SPINE.md, spine/CLAUSE-MAP.tsv and correspondence/ (the Lean
contracts and the correspondence table). Tables (.tsv) receive their header line only, never a template's example rows. Templates are copied from the assets of the skills in this
collection when they are installed next to this one; a missing template is replaced by a one-line placeholder and
reported. Existing files are never overwritten unless --force is given.

The script writes templates only. It decides nothing: every decision in BRIEF.md is the author's.

Usage:
    python3 -I init_campaign.py WORKDIR --route {L,S,LS} [--title "..."] [--dry-run] [--force]
"""
import argparse
import json
import sys
from pathlib import Path

SKILLS = Path(__file__).resolve().parents[2]          # .../skills
DIRS = ['spine', 'prompts', 'prompts/superseded', 'proposals', 'reviews', 'rollout', 'notes', 'snapshots']
DIRS_BY_ROUTE = {'L': ['correspondence'], 'S': ['map/dossiers', 'search'],
                 'LS': ['correspondence', 'map/dossiers', 'search']}

# destination -> list of candidate sources (first existing one wins), relative to the skills directory
FILES = {
    'BRIEF.md': ['enslopify/assets/BRIEF.template.md'],
    'MORNING.md': ['enslopify/assets/MORNING.template.md'],
    'REGISTER.md': ['enslopify/assets/REGISTER.template.md'],
    'NOTATION.md': ['enslopify/assets/NOTATION.template.md'],
    'statement.md': ['honest-publication/assets/statement-page.template.md'],
    'DISCLOSURE.md': ['honest-publication/assets/disclosure-wordings.md'],
    'STYLE.md': ['exposition-standards/assets/STYLE-template.md'],
    'DETAIL-STANDARD.md': ['exposition-standards/assets/DETAIL-STANDARD-template.md'],
    'TERMINOLOGY.tsv': ['exposition-standards/assets/terminology-header.tsv'],
    'spine/SPINE-NATURAL.md': ['statement-spine/assets/SPINE-NATURAL-template.md'],
    'spine/DRIFT-LOG.md': ['statement-spine/assets/drift-log-template.md'],
    'agents.json': ['writing-workflow/assets/agents.example.json'],
    'rollout/section-cycle.json': ['writing-workflow/assets/rollout.section-cycle.example.json'],
    'rollout/fixup.json': ['writing-workflow/assets/rollout.fixup.example.json'],
    'rollout/revision.json': ['writing-workflow/assets/rollout.revision.example.json'],
}
LEAN_FILES = {
    'spine/SPINE.md': ['statement-spine/assets/SPINE-template.md'],
    'spine/CLAUSE-MAP.tsv': ['statement-spine/assets/clause-map-header.tsv'],
    'correspondence/correspondence.tsv': ['honest-publication/assets/correspondence.template.tsv'],
}
MAP_FILES = {
    'map/TOY.md': ['proof-skeleton/assets/toy-template.md'],
    'map/MAP.md': ['proof-skeleton/assets/map-template.md'],
    'map/NEW-MATH.md': ['proof-skeleton/assets/new-math-template.md'],
    'map/DOSSIER-TEMPLATE.md': ['proof-skeleton/assets/dossier-template.md'],
    'map/DEAD-ENDS.md': [],
    'search/verdicts-header.tsv': ['simplification-search/assets/verdicts-header.tsv'],
}
GROUP_FILES = {                      # route S: the handoff bundle that replaces the clause map
    'spine/GROUPS.tsv': ['statement-spine/assets/GROUPS.template.tsv'],
    'spine/CONTRACTS.md': [],
}
FILES_BY_ROUTE = {'L': LEAN_FILES, 'S': {**MAP_FILES, **GROUP_FILES}, 'LS': {**LEAN_FILES, **MAP_FILES}}
DEAD_ENDS = """# Dead ends

Approaches known to fail, one entry each: the idea, the reason it fails (a counterexample or the failing step), the
source of the refutation (an audit id or a ledger entry), the date. Never delete an entry.
"""

CONTRACTS = """# Handoff contracts

One row per quantity or statement that one group of frozen statements hands to another, written by the orchestrator.

| contract | quantity or statement, exact form | owner group | consumer groups | status |
|---|---|---|---|---|
"""

README = """# Working files (private)

Working tree of an enslopification campaign (route {route}), created by init_campaign.py. Decisions: BRIEF.md. Binding rules:
STYLE.md and DETAIL-STANDARD.md. Progress: REGISTER.md and MORNING.md. The canonical manuscript lives elsewhere
and is edited by the editor only. Superseded prompts go to prompts/superseded/ and are never reused.
"""


ROUTE_S_VARS = {                     # route S: the handoff bundle of statement-spine replaces the Lean inputs
    'spine': '{{work}}/spine/SPINE-NATURAL.md', 'contracts': '{{work}}/spine/CONTRACTS.md',
    'contracts_name': 'CONTRACTS.md', 'clause_map': '{{work}}/spine/GROUPS.tsv', 'map_name': 'GROUPS.tsv',
    'map_check_args': "--id-col '^group' --dest-col '^file' --manifest", 'correspondence': [],
    'authority': '{{route_note}}',
    'lean': 'SET-ME: the directory holding the source and the audit reports',
    'lean_commit': "SET-ME: the source's commit or dated revision",
    'graph_hint': 'SET-ME: where the statement graph and the dossiers are',
    'route_note': ('There is no Lean: the authority is the frozen statements, the source lines named in the register '
                   'column provenance, and the audit reports of each departure from the source. Arguments here are '
                   'audited, never verified.'),
}


def route_s_vars(text):
    """Set the route-S values of the section-cycle config (the fix-up and revision configs inherit them)."""
    cfg = json.loads(text)
    cfg.setdefault('vars', {}).update(ROUTE_S_VARS)
    return json.dumps(cfg, indent=2, ensure_ascii=False) + '\n'


def main() -> int:
    ap = argparse.ArgumentParser(
        description='Create the working tree of an enslopification campaign from the collection\'s templates.',
        epilog='Example: python3 -I init_campaign.py ~/my-paper-work --route S --title "A modular proof of ..."')
    ap.add_argument('workdir', help='directory to create or complete')
    ap.add_argument('--route', choices=['L', 'S', 'LS'], required=True,
                    help='L: Lean only; S: manuscript only; LS: both')
    ap.add_argument('--title', default='<title of the manuscript>', help='title substituted into BRIEF.md')
    ap.add_argument('--dry-run', action='store_true', help='list what would be created; write nothing')
    ap.add_argument('--force', action='store_true', help='overwrite existing files')
    a = ap.parse_args()

    root = Path(a.workdir).expanduser()
    created, kept, missing = [], [], []
    for d in DIRS + DIRS_BY_ROUTE[a.route]:
        p = root / d
        if not p.exists():
            created.append(f'{d}/')
            if not a.dry_run:
                p.mkdir(parents=True, exist_ok=True)
    files = {**FILES, **FILES_BY_ROUTE[a.route]}
    for dest, cands in [('README.md', [])] + list(files.items()):
        p = root / dest
        if p.exists() and not a.force:
            kept.append(dest)
            continue
        if dest == 'README.md':
            text = README.format(route=a.route)
        elif dest == 'map/DEAD-ENDS.md':
            text = DEAD_ENDS
        elif dest == 'spine/CONTRACTS.md':
            text = CONTRACTS
        else:
            src = next((SKILLS / c for c in cands if (SKILLS / c).is_file()), None)
            if src is None:
                missing.append(f'{dest} (template not installed: {cands[0]})')
                text = f'# {Path(dest).stem}\n\nTemplate not found ({cands[0]}); fill in by hand.\n'
            else:
                text = src.read_text(encoding='utf-8')
                if dest.endswith('.tsv'):          # header and comment lines only; never the example rows
                    lines = text.splitlines(keepends=True)
                    keep = [l for l in lines if l.startswith('#')]
                    first = next((l for l in lines if not l.startswith('#')), '')
                    text = ''.join(keep) + first
        if dest.startswith('rollout/'):          # installed configs extend each other under their new names
            text = text.replace('"rollout.section-cycle.example.json"', '"section-cycle.json"')
        if dest == 'rollout/section-cycle.json' and a.route == 'S':
            text = route_s_vars(text)
        if dest == 'BRIEF.md':
            text = text.replace('<title of the manuscript>', a.title)
        created.append(dest)
        if not a.dry_run:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding='utf-8')
    verb = 'would create' if a.dry_run else 'created'
    for x in created:
        print(f'{verb}: {x}')
    for x in kept:
        print(f'kept (exists): {x}')
    for x in missing:
        print(f'placeholder: {x}')
    print(f'init_campaign: {len(created)} {verb}, {len(kept)} kept, {len(missing)} placeholders in {root}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
