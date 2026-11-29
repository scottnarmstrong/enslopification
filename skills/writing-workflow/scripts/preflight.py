#!/usr/bin/env python3
"""Launch verification: check every job before a fan-out, and its log a minute after (L47).

Usage:
  preflight.py --job PROMPT OUTPUT LOG [--job ...]  [--jobs FILE|-]  [--min-words N] [--overwrite]
  preflight.py --check-logs --wait S  (same job arguments)           after the launch

Before the launch, for every job (given with --job, or as JSON lines {"prompt": ..., "output": ..., "log": ...}
in --jobs FILE, `-` for standard input):
  - the prompt path is absolute, the file exists, is not empty, has at least N words (default 50, or
    $ENSLOP_PREFLIGHT_MIN_WORDS) and no unresolved {{placeholder}} or SET-ME;
  - the output path is absolute, its parent directory exists, and the output does not exist yet (unless
    --overwrite), so that a stale file is never mistaken for the new report;
  - the log path is absolute and its parent directory exists.
After the launch, with --check-logs --wait S: every log file exists and is not empty within S seconds (poll
once a second). A log that stays empty means the job did not start, or is blocked: look at it, do not wait.

Assumes: jobs write a log from their first seconds (a CLI banner counts) and prompts are rendered files. Does not
check: that the prompt says the right thing, that the agent's permissions or quota allow the work (agent_cli.py
--preflight tests permissions), or that a non-empty log means progress.

Exit status: 0 every job passed; 1 at least one failure; 2 usage or input error.
Example: preflight.py --job /w/p1.md /w/out/r1.md /w/logs/r1.log --job /w/p2.md /w/out/r2.md /w/logs/r2.log
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
from pathlib import Path

PLACEHOLDER = re.compile(r"\{\{\s*[A-Za-z_][A-Za-z0-9_.-]*\s*\}\}")


def read_jobs(a: argparse.Namespace) -> list[dict]:
    jobs = [{"prompt": p, "output": o, "log": l} for p, o, l in (a.job or [])]
    if a.jobs:
        try:
            src = sys.stdin.read() if a.jobs == "-" else Path(a.jobs).read_text(encoding="utf-8")
        except OSError as e:
            print(f"preflight: {e}", file=sys.stderr)
            sys.exit(2)
        for n, line in enumerate(src.splitlines(), 1):
            if not line.strip():
                continue
            try:
                d = json.loads(line)
                jobs.append({k: str(d[k]) for k in ("prompt", "output", "log")})
            except (json.JSONDecodeError, KeyError, TypeError):
                print(f"preflight: --jobs line {n}: need a JSON object with prompt, output and log", file=sys.stderr)
                sys.exit(2)
    return jobs


def check_before(job: dict, min_words: int, overwrite: bool) -> list[str]:
    bad: list[str] = []
    p, o, l = Path(job["prompt"]), Path(job["output"]), Path(job["log"])
    for what, path in (("prompt", p), ("output", o), ("log", l)):
        if not path.is_absolute():
            bad.append(f"{what} path is not absolute: {path}")
    if p.is_file():
        text = p.read_text(encoding="utf-8", errors="replace")
        words = len(text.split())
        if words < min_words:
            bad.append(f"prompt has {words} word(s), at least {min_words} required: {p}")
        for m in sorted(set(PLACEHOLDER.findall(text)))[:5]:
            bad.append(f"prompt has an unresolved placeholder {m}: {p}")
        if "SET-ME" in text:
            bad.append(f"prompt contains SET-ME: {p}")
    else:
        bad.append(f"prompt file does not exist: {p}")
    if not o.parent.is_dir():
        bad.append(f"output directory does not exist: {o.parent}")
    if o.exists() and not overwrite:
        bad.append(f"output already exists (use --overwrite to replace it): {o}")
    if not l.parent.is_dir():
        bad.append(f"log directory does not exist: {l.parent}")
    return bad


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="Verify agent jobs before launch (prompt, output, log paths) and their logs after launch.",
        epilog="Example: preflight.py --job /w/p1.md /w/out/r1.md /w/logs/r1.log --min-words 100\n"
               "         preflight.py --check-logs --wait 60 --job /w/p1.md /w/out/r1.md /w/logs/r1.log",
        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--job", nargs=3, action="append", metavar=("PROMPT", "OUTPUT", "LOG"),
                    help="one job (repeatable)")
    ap.add_argument("--jobs", metavar="FILE", help="JSON lines with prompt, output, log ('-' for standard input)")
    ap.add_argument("--min-words", type=int, default=int(os.environ.get("ENSLOP_PREFLIGHT_MIN_WORDS", "50")),
                    help="minimum words in a prompt (default 50, or $ENSLOP_PREFLIGHT_MIN_WORDS)")
    ap.add_argument("--overwrite", action="store_true", help="allow an output that already exists")
    ap.add_argument("--check-logs", action="store_true",
                    help="after the launch: every log must exist and be non-empty within --wait seconds")
    ap.add_argument("--wait", type=float, default=60.0, help="seconds to wait for the logs (default 60)")
    a = ap.parse_args(argv)
    jobs = read_jobs(a)
    if not jobs:
        ap.error("give at least one --job or --jobs")
    failures = 0
    if a.check_logs:
        deadline = time.monotonic() + max(0.0, a.wait)
        pending = [j for j in jobs]
        while True:
            pending = [j for j in pending
                       if not (Path(j["log"]).is_file() and Path(j["log"]).stat().st_size > 0)]
            if not pending or time.monotonic() >= deadline:
                break
            time.sleep(min(1.0, max(0.0, deadline - time.monotonic())))
        for j in pending:
            failures += 1
            state = "is empty" if Path(j["log"]).is_file() else "does not exist"
            print(f"FAIL  log {state} after {a.wait:g} s: {j['log']}")
        print(f"preflight: {len(jobs) - len(pending)} of {len(jobs)} log(s) alive after launch; {failures} failure(s)")
        return 1 if failures else 0
    for j in jobs:
        bad = check_before(j, a.min_words, a.overwrite)
        failures += len(bad)
        for b in bad:
            print(f"FAIL  {b}")
    print(f"preflight: {len(jobs)} job(s) checked before launch; {failures} failure(s)")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
