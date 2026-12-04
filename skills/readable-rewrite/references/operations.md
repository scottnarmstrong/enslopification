# Operations

## Launching writers headless

One writer per section, each in its own working directory outside any shared checkout:

```
WORK/<key>/paper/       a full copy of the paper (pilot sections final), with build.sh
WORK/<key>/notes/       BRIEF.md, UNDERSTANDING.md, PLAN.md, REPORT.md, page PNGs
WORK/<key>/logs/        status (start/end lines with rc), out.md, err
```

`scripts/run_writer.sh` builds the directory, fills the brief and runs the writer. For Claude Code:

```
claude -p "$(cat notes/BRIEF.md)" --model <strongest> --effort xhigh --permission-mode dontAsk \
  --add-dir <old paper> --add-dir <pilot> --add-dir <rulebook dir> --add-dir <admired paper> \
  --allowedTools Read Grep Glob "Edit(paper/sections/<file>)" "Edit(notes/**)" \
  "Bash(bash paper/build.sh)" "Bash(pdftoppm:*)" "Bash(pdftotext:*)" "Bash(grep:*)" "Bash(wc:*)" "Bash(diff:*)" \
  "Bash(python3 <scripts>/measure_taste.py:*)"
```

`scripts/measure_taste.py [--base OLD] [--pages N] [--list] [--gate] DIR` counts the rulebook's countable rules
(definitions, paragraphs over the inline-formula threshold, inline built-up fractions, described step markers,
numbered constants, listed words, uncited numbered displays) per file, against the baseline if given.

Lessons from campaign C:
- In `dontAsk` mode, file writes are governed by `Edit(path)` rules; `Write(path)` rules are not matched, and a writer
  given only `Write` rules prints its file to stdout instead. Relative paths resolve against the working directory.
- Tell writers not to launch background subagents: a headless session kills them when it ends, and their results are
  lost.
- Fill placeholders with Python `str.replace`, never `sed`: `sed` turns `\r` of `\ref` into a carriage return.
- Do not stop jobs with `pkill -f <pattern>` when the pattern also matches your own shell command; check the process
  list first.
- Copy read-only sources with `chmod u+w` afterwards, or later copies into the tree fail.
- An account can hit a usage limit mid-run (one writer stopped after 20 minutes, with its notes and half its section
  written). Relaunch it on another account with `RESUME=1 run_writer.sh ...`: the old logs are kept and the new
  writer continues from the notes and the partly rewritten files.
- Spread writers over accounts by remaining quota, and check each account can run the chosen model with a one-line
  prompt first. A writer took 45-60 minutes for 8-15 pages of old text.
- Write a waiter that exits when every `logs/status` has an `end` line (or one ends with a nonzero code), and run it
  in the background, so the orchestrator is woken when the roll-out lands.
- Never edit a launcher script while jobs started from it are running. Bash reads a script as it executes it, so a
  running launcher picks up the edited bytes after its agent exits, fails with a syntax error, and never writes its
  `end` line: in campaign C nine writers finished their work but the waiter never fired. Copy the script to a new
  name, or wait for the jobs to end.
- Read-only checkers under `codex exec`: outside a git repository add `--skip-git-repo-check`, and outside a terminal
  redirect stdin from `/dev/null`, or the run waits on stdin until it times out.
- A waiter that falls back on `pgrep -f <pattern>` must not match its own command line (write the pattern as
  `[r]un_writer.sh`); otherwise it waits forever.

## A line-numbered PDF for the author

The author comments by page and line. Build a copy of the paper with `scripts/lineno-preamble.tex` inserted before
`\begin{document}` and `\linenumbers` after it. Its amsmath patch keeps the numbering of the lines around displayed
equations, which plain `lineno` loses.

## Reading guide

Give the author, with the PDF: the pages to read first (an opening, a central proof, a construction), the pages to
skim, and the writers' questions with their page numbers. Keep critic predictions sealed until he has commented.
