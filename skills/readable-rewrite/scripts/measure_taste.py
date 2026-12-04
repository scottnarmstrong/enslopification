#!/usr/bin/env python3
"""Measure the countable rules of a rulebook over LaTeX sources, with an optional baseline and gate.

Usage:
  measure_taste.py [--base OLD_DIR] [--pages N] [--base-pages N] [--inline-max 15] [--words REGEX,REGEX,...]
                   [--list] [--gate] [--gate-on METRIC,...] [--max-defs-per-page X] NEW_DIR

Pass directories that hold exactly the document's sources (for instance its `sections/`): every *.tex file below them
is read, and a file is matched with its counterpart by its path relative to the directory. Comments, escaped `\\$`
and `\\%`, and the line break `\\\\` are masked first, keeping line numbers. Per file and in total it counts:
  defs      local definitions (\\coloneqq, \\eqqcolon, :=)
  dense     text blocks (between blank lines and displays; comment lines do not split them) with at least
            --inline-max inline formulas ($...$ or \\(...\\))
  frac      occurrences of \\frac, \\dfrac or \\tfrac inside inline formulas
  steps     step markers with a description (\\emph{Step 2: ...} or \\emph{Step 2 (...)}); a bare \\emph{Step 2.} is fine
  serial    numbered constants (C_1, c_{2}); reported, not gated by default, since a paper may name a fixed constant
  words     hits of the word list in the prose, outside math, commands and reference arguments (default: key,
            recall, already, cost(s); add `measurab` to count the formalization-only hypotheses)
  uncited   numbered display rows (equation, align, gather, multline, flalign, alignat; starred ones only with \\tag)
            that have no label, or whose label is never cited (\\ref, \\eqref, \\cref, \\autoref, ..., starred forms,
            several labels per call, \\hyperref[...]) anywhere in NEW_DIR
--pages gives the page count of NEW_DIR's PDF, for definitions per page. --list prints the place of every hit. --gate
exits 1 if any metric of --gate-on (default dense,frac,steps,words,uncited) is nonzero in NEW_DIR, or if definitions
per page exceed --max-defs-per-page. Exit 2 on bad input. It counts patterns; it does not judge whether a definition,
a word or a long paragraph is justified, and it does not read macros the paper defines for numbering or references.
"""
import argparse
import math
import os
import re
import sys

KEYS = ('defs', 'dense', 'frac', 'steps', 'serial', 'words', 'uncited')
DEFAULT_GATE = 'dense,frac,steps,words,uncited'
DEFAULT_WORDS = r'\bkey\b,\brecall\b,\balready\b,\bcosts?\b'

BR, ESC, COM, DISP, CMD = '\x01', '\x02', '\x03', '\x04', '\x05'   # masks; each keeps the length of what it hides
DEF = re.compile(r'\\coloneqq(?![A-Za-z])|\\eqqcolon(?![A-Za-z])|(?<![:\\]):=')
DISPLAY_ENVS = r'equation|align|alignat|gather|multline|flalign|eqnarray|displaymath|math'
DISPLAY = re.compile(r'\\begin\{(' + DISPLAY_ENVS + r')(\*?)\}.*?\\end\{\1\2\}|\\\[.*?\\\]|\$\$.*?\$\$', re.S)
NUMBERED = re.compile(r'\\begin\{(equation|align|alignat|gather|multline|flalign)(\*?)\}(.*?)\\end\{\1\2\}', re.S)
ROWED = ('align', 'alignat', 'gather', 'flalign')
INLINE = re.compile(r'\$([^$]+?)\$|\\\((.+?)\\\)', re.S)
FRAC = re.compile(r'\\[dt]?frac(?![A-Za-z])')
STEP = re.compile(r'\\(?:emph|textit|textbf)\{\s*Step\s*~?\s*[0-9A-Za-z]+\s*[:(\u2014-]')
SERIAL = re.compile(r'(?<![A-Za-z\\])[Cc]_\{?[1-9]\d*\}?')
LABEL = re.compile(r'\\label\{([^}]*)\}')
CITE = re.compile(r'\\(?:eqref|ref|cref|Cref|autoref|Autoref|labelcref|pageref|vref|nameref|crefrange|Crefrange)'
                  r'\*?\{([^}]*)\}|\\hyperref\[([^\]]*)\]')
ARGCMD = re.compile(r'\\(?:label|[A-Za-z]*ref|[A-Za-z]*cite[a-z]*|input|include|begin|end|usepackage|url|href|'
                    r'hyperref|bibliography[a-z]*)\*?(?:\[[^\]]*\])*(?:\{[^}]*\})?')


def blank(m, ch):
    return ''.join(c if c == '\n' else ch for c in m.group(0))


def mask(text):
    """Comments, escapes and line breaks masked, same length, so offsets keep their line numbers."""
    t = text.replace('\\\\', BR * 2)
    t = re.sub(r'\\[$%&#_{}]', lambda m: ESC * 2, t)
    return re.sub(r'%[^\n]*', lambda m: COM * len(m.group(0)), t)


def line_of(text, pos):
    return text.count('\n', 0, pos) + 1


def tex_files(root):
    out = {}
    for d, _, fs in os.walk(root):
        for f in fs:
            if f.endswith('.tex'):
                out[os.path.relpath(os.path.join(d, f), root)] = os.path.join(d, f)
    return out


def numbered_rows(t):
    """(offset, label or None) for each numbered display row of a masked text."""
    out = []
    for m in NUMBERED.finditer(t):
        env, star, body = m.group(1), m.group(2), m.group(3)
        base = m.start(3)
        if env in ROWED:
            rows, k = [], 0
            for part in body.split(BR * 2):
                rows.append((base + k, part))
                k += len(part) + 2
        else:
            rows = [(base, body)]
        for off, row in rows:
            if not row.strip(' \t\n' + COM + BR):
                continue
            tagged = '\\tag' in row
            if star and not tagged:
                continue
            if not star and ('\\notag' in row or '\\nonumber' in row) and not tagged:
                continue
            lab = LABEL.search(row)
            lead = len(row) - len(row.lstrip(' \t\n' + COM + BR))
            out.append((m.start() if off == base else off + lead, lab.group(1) if lab else None))
    return out


def measure_file(text, words, inline_max):
    c = dict.fromkeys(KEYS, 0)
    hits = {k: [] for k in KEYS}
    t = mask(text)
    c['defs'] = len(DEF.findall(t))
    flat = DISPLAY.sub(lambda m: blank(m, DISP), t)          # displays hidden, lines kept non-blank
    pos = 0
    for para in re.split(r'(\n[ \t]*\n|[\x04\n]*\x04[\x04\n]*)', flat):   # text blocks between blank lines and displays
        n = len(INLINE.findall(para))
        if n >= inline_max:
            c['dense'] += 1
            hits['dense'].append((line_of(flat, pos + len(para) - len(para.lstrip())), f'{n} inline formulas'))
        pos += len(para)
    for m in INLINE.finditer(flat):
        for f in FRAC.finditer(m.group(0)):
            c['frac'] += 1
            hits['frac'].append((line_of(flat, m.start() + f.start()), m.group(0)[:60]))
    for m in STEP.finditer(t):
        c['steps'] += 1
        hits['steps'].append((line_of(t, m.start()), t[m.start():m.start() + 60].split('\n')[0]))
    for m in SERIAL.finditer(t):
        c['serial'] += 1
        hits['serial'].append((line_of(t, m.start()), m.group(0)))
    prose = INLINE.sub(lambda m: blank(m, DISP), flat)
    prose = ARGCMD.sub(lambda m: blank(m, CMD), prose)
    prose = re.sub(r'\\[A-Za-z]+', lambda m: CMD * len(m.group(0)), prose)
    for w in words:
        for m in w.finditer(prose):
            c['words'] += 1
            hits['words'].append((line_of(prose, m.start()), m.group(0)))
    return c, hits, t


def measure_tree(root, words, inline_max):
    res, masked = {}, {}
    for rel, p in sorted(tex_files(root).items()):
        with open(p, encoding='utf-8', errors='replace') as fh:
            c, hits, t = measure_file(fh.read(), words, inline_max)
        res[rel], masked[rel] = (c, hits), t
    cited = set()
    for t in masked.values():
        for m in CITE.finditer(t):
            cited.update(x.strip() for x in (m.group(1) or m.group(2)).split(','))
    for rel, t in masked.items():
        c, hits = res[rel]
        for off, lab in numbered_rows(t):
            if lab is None or lab not in cited:
                c['uncited'] += 1
                hits['uncited'].append((line_of(t, off), lab or '(numbered, no label)'))
    return res


def total(res):
    return {k: sum(c[k] for c, _ in res.values()) for k in KEYS}


def positive(x):
    v = float(x)
    if not math.isfinite(v) or v <= 0:
        raise argparse.ArgumentTypeError('must be a positive number')
    return v


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('new')
    ap.add_argument('--base')
    ap.add_argument('--pages', type=positive)
    ap.add_argument('--base-pages', type=positive)
    ap.add_argument('--inline-max', type=int, default=15)
    ap.add_argument('--words', default=DEFAULT_WORDS)
    ap.add_argument('--list', action='store_true')
    ap.add_argument('--gate', action='store_true')
    ap.add_argument('--gate-on', default=DEFAULT_GATE)
    ap.add_argument('--max-defs-per-page', type=positive)
    a = ap.parse_args(argv)
    if not os.path.isdir(a.new) or (a.base and not os.path.isdir(a.base)):
        print('measure_taste: not a directory', file=sys.stderr)
        return 2
    if a.inline_max < 1:
        print('measure_taste: --inline-max must be at least 1', file=sys.stderr)
        return 2
    gate_on = [g for g in a.gate_on.split(',') if g]
    if any(g not in KEYS[1:] for g in gate_on):
        print('measure_taste: --gate-on takes metrics among ' + ','.join(KEYS[1:]), file=sys.stderr)
        return 2
    try:
        words = [re.compile(w, re.I) for w in a.words.split(',') if w]
    except re.error as e:
        print(f'measure_taste: bad --words pattern: {e}', file=sys.stderr)
        return 2
    new = measure_tree(a.new, words, a.inline_max)
    if not new:
        print('measure_taste: no .tex files in', a.new, file=sys.stderr)
        return 2
    base = measure_tree(a.base, words, a.inline_max) if a.base else None
    print('| file | ' + ' | '.join(KEYS) + ' |')
    print('|---' * (len(KEYS) + 1) + '|')

    def cell(k, c_new, c_old):
        return f'{c_old[k]} -> {c_new[k]}' if c_old is not None else str(c_new[k])

    zero = dict.fromkeys(KEYS, 0)
    for rel in sorted(set(new) | set(base or {})):
        c_new = new[rel][0] if rel in new else zero
        c_old = (base[rel][0] if rel in base else zero) if base is not None else None
        print(f'| {rel} | ' + ' | '.join(cell(k, c_new, c_old) for k in KEYS) + ' |')
    t_new, t_old = total(new), (total(base) if base else None)
    print('| **total** | ' + ' | '.join(cell(k, t_new, t_old) for k in KEYS) + ' |')
    dpp = None
    if a.pages:
        dpp = t_new['defs'] / a.pages
        line = f'definitions per page: {dpp:.2f} ({t_new["defs"]} in {a.pages:g} pages)'
        if t_old and a.base_pages:
            line += f'; base {t_old["defs"] / a.base_pages:.2f} ({t_old["defs"]} in {a.base_pages:g} pages)'
        print(line)
    if a.list:
        for rel, (_, hits) in sorted(new.items()):
            for k in KEYS[1:]:
                for ln, what in hits[k]:
                    print(f'{rel}:{ln}: {k}: {what}')
    if a.gate:
        bad = [k for k in gate_on if t_new[k]]
        if a.max_defs_per_page is not None:
            if dpp is None:
                print('measure_taste: --max-defs-per-page needs --pages', file=sys.stderr)
                return 2
            if dpp > a.max_defs_per_page:
                bad.append('defs per page')
        if bad:
            print('GATE FAILED: ' + ', '.join(bad))
            return 1
        print('GATE PASSED')
    return 0


if __name__ == '__main__':
    sys.exit(main())
