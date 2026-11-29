# The agent layer and the roll-out driver

Every agent job in this collection runs through `agent_cli.py` (one job), `rollout.py` (stages for several units,
in parallel, resumably) and `make_packet.py` with `verify_packet.py` (frozen packets), all in
[`../scripts/`](../scripts/). Other skills ship **configs and prompt templates** for this layer, never their own
drivers. Every field is listed here; an unknown field is an error.

## Agent profiles

A JSON object of named profiles (`--agents FILE`, the config's `agents`, or `$ENSLOP_AGENTS`). Keys starting with
`_` are notes. Example: [`agents.example.json`](../assets/agents.example.json); CLIs, models, permissions, quota:
[agent profiles](agent-profiles.md).

| field | meaning | default |
|---|---|---|
| `argv` | the command, a list; placeholders allowed (`{{model}}`, `{{effort}}`, `{{cwd}}`, `{{prompt_file}}`, job variables) | required |
| `model`, `effort` | values of `{{model}}`, `{{effort}}` | none |
| `family` | model family; a review stage requires it of its reviewers and of the writer it reads, and refuses equal families | none |
| `stdin` | `prompt` (prompt on standard input) or `none` (put `{{prompt_file}}` in argv) | `prompt` |
| `stdout` | `report`: stdout is the deliverable, saved as the report; `log`: the agent writes files | `log` |
| `timeout_s` | the process group is killed after this many seconds | 14400 |
| `retries` | further attempts after a failure (never after a quota stop or a protect violation) | 1 |
| `fail_patterns` | quota texts (case-insensitive substrings; `re:` prefixes a regex), searched in the end (`fail_scan_chars`) of the current attempt's output; after exit 0 only an output of at most `fail_max_chars` (default 1000) counts, so a report that mentions a limit is not a quota stop | usage limit, rate limit, quota exceeded, ... |
| `min_chars` | minimum report length (report mode) | 0 (an empty report always fails) |
| `report_start` | regex: text before its first match (interim progress) is cut; no match means the report is rejected | none |
| `require_last_block` | regexes that must each match in the report's last block (the text after the last blank line): normally a coverage line and a verdict line ([L22](../../enslopify/references/lessons-learned.md#l22)) | none |
| `strip_lines` | regexes; matching lines are removed from a report (a banner) | none |
| `env`, `vars` | extra environment variables; default placeholder values (job variables override) | none |
| `extends` | a profile whose fields this one inherits (`vars` and `env` merge) | none |

## Placeholders

`{{name}}` in templates, configs and argv; LaTeX braces are safe. An unknown name is an error, checked before
anything runs. `{{{{` is a literal `{{`. A list value is joined with `, ` in text; in argv and list fields (`seed`,
`packet`, `protect`, `expect`, `check`, `build`) an element that is exactly one placeholder expands to several
elements, none for an empty list.

## One job: `agent_cli.py`

`run_job` renders the command, sends the prompt, waits, and accepts the job only if exit status is 0, no fail
pattern appears, the report passes `min_chars`, `report_start`, `require_last_block` and `require`, and every
expected file exists and is not empty; otherwise it retries once. A fail pattern stops at once (`quota`), as does a
change under a protected path (`protect`, listed in `<job>.protect.txt`). A failed report is kept as
`<report>.rejected`.

The agent runs in its own process group, stdout going to a file; it survives its driver's death and a restarted driver
**adopts** it (`<job>.running`, `.exit`, `.protect.json`). From the command line: `--prompt`, `--var NAME=VALUE`,
`--out` (a report), `--expect`, `--protect`, `--dry-run`, `--list`, and the **permission preflight** `--preflight --read
FILE --run COMMAND --write-test denied|allowed`, which tests what the profile may read, run and write and applies none
of its report-format rules. Launch verification of prompt paths and text, output paths and logs is the other script,
`preflight.py`.

## The rollout config

| field | meaning |
|---|---|
| `workdir` | state directory, relative to the config (`--workdir` overrides) |
| `agents` | profiles: a path, a list of paths (the first that exists), or an inline object |
| `limits` | semaphores, e.g. `{"writer": 4, "reviewer": 6}`; a stage may name another. These numbers are the concurrency the author approved |
| `vars` | variables for every unit (`--var NAME=VALUE` overrides; a value starting with `[` is a JSON list) |
| `units` | `{"<key>": {"title", "pages", "vars"}}`; keys use letters, digits, `_ . -` |
| `stages` | the stages, run in order for every unit |
| `protect`, `protect_exclude` | paths hashed before and after every write and review job; name globs ignored (always `.git`, `.lake`, `__pycache__`) |
| `packet_repos`, `packet_exclude` | repositories whose git HEAD every manifest records; globs left out of packets |
| `extends` | a base config: `vars`, `units`, `limits` merge key by key; `stages` replace |

Relative paths resolve against the config that wrote them. A value containing `SET-ME` is refused once a template
uses it, so example configs cannot run unedited.

**Stage fields.** Every stage has `name` (unique), `kind`, and optionally `when_status` (run only for units whose
STATUS is in this list) and `vars`.

| field | kinds | meaning |
|---|---|---|
| `profile` | write, review | agent profile |
| `prompt` | write | template path, or a list concatenated in order (base, addendum, items) |
| `seed` | write | files, directories or globs copied into the stage directory first (never overwriting) |
| `from` | write, review | a stage whose outputs are copied in first (write) and which sets `{{prev_dir}}` |
| `reports` | write, review | the stage that `{{reports_dir}}` and `{{packet}}` refer to (default: the last review stage) |
| `expect` | write | files that must exist and be non-empty afterwards; name one the stage creates (a response table) |
| `check` | write | a command or list, run in the stage directory; non-zero gives the writer one retry with the output quoted; failing again, the stage is not done |
| `inbox` | write | append the unit's `INBOX.md` (default true) |
| `cwd`, `limit`, `protect` | write, review | working directory (default: the stage directory); semaphore (default `writer` or `reviewer`); extra protected paths |
| `reviews` | review | `{"name": TEMPLATE}`; a template is a path, a list, or `{"prompt", "foreach", "profile", "min_chars", "require"}`; with `foreach` (a list variable) one job per item, `name-<item>` |
| `packet`, `packet_exclude` | review | `[DEST=]PATH` entries frozen into `<stage>/packet/` (default `proposal={{prev_dir}}`); extra globs left out |
| `min_chars`, `require` | review | minimum length; a regex every report must match, normally the verdict line |
| `build` | review | like `check`, run before the packet is frozen (recompile the PDF, `check_coverage.py`); the output is frozen as `build.txt`; a failure stops the stage before any review |
| `allow_same_family` | review | permit a reviewer of the writer's family or without `family` (logged as a warning) |
| `report`, `pattern`, `verdict_line`, `pass`, `fail` | verdict | the report to read; a regex on its last verdict line, anchored after "Verdict" (`(?i)verdict\W+deliver\b`, because a bare `DELIVER` matches "NOT YET (do not DELIVER)"); the regex that finds verdict lines; the STATUS written when it matches or not |

## Template variables

| variable | value |
|---|---|
| `{{key}}`, `{{title}}`, `{{pages}}` | the unit's key, title (default: the key) and page allowance |
| `{{stage}}`, `{{stage_dir}}`, `{{unit_dir}}`, `{{workdir}}`, `{{config_dir}}`, `{{driver_dir}}` | this stage and its directory; the unit's directory; the workdir; the config's directory; the directory of `rollout.py` |
| `{{unit_keys}}` | one line per unit, `KEY — title` (request addresses) |
| `{{prev_dir}}`, `{{prev_stage}}`, `{{reports_dir}}`, `{{reports_stage}}` | the `from` stage, else the last write stage before; the `reports` stage, else the last review stage before |
| `{{packet}}` | in a review stage its packet; in a write stage the packet of `{{reports_dir}}` |
| `{{common}}` | the text of the file named by the variable `common`, rendered |
| `{{inbox}}` | the unit's `INBOX.md` (if a template uses it, nothing is appended) |
| `{{name}}`, `{{review}}`, `{{item}}`, `{{item_slug}}` | in review jobs: job name, review name, foreach item |
| any variable | stage `vars` over unit `vars` over config `vars`; a variable may use others |

Agents also receive `ENSLOP_UNIT`, `_STAGE`, `_JOB`, `_STAGE_DIR`, `_EXPECT`, `_REPORT` and `_ATTEMPT`.

## State, resuming, failures

`<workdir>/progress.log` has one line per event; `<workdir>/<key>/` holds `STATUS`, `INBOX.md` (requests for the
next writer; `inbox-archive.md` keeps delivered ones) and one directory per stage (`prompt.md`, outputs, logs,
`check-N.txt`, `build.txt`, `packet/` with `manifest.json`, `.done`).

A stage with `.done` is skipped; in an unfinished review stage a report that passes the rules of a fresh one (closing
block included) and answers the same prompt is kept and only the missing jobs run; a verdict stage reruns only when
its report changed. A resumed review stage refuses a packet whose files or sources changed since the freeze. **A
`.done` stage is never rerun, so when an authority input or a prompt changes, run the stage again under a new
name** (a new stage name in the config, as the fix-up does), never by trusting the old evidence. `--status` prints
one line per unit.

Failures: a non-zero exit, timeout, missing `expect` file or incomplete report is retried once, then stops the unit
(a report is kept as `.rejected`). Quota text: no retry, no new job of that profile this run; rerun after the reset.
A changed protected file: no retry, no new job of any profile; restore it first. A failing `check` gets one retry
quoting the output; a failing `build` runs no review (`BUILD FAILED`). A killed driver leaves its agents running;
the next run adopts them. A template or config error runs nothing (exit 2).

Exit status: 0 when every selected unit finished its selected stages, 1 otherwise, 2 for config errors.

## Writing a config for another skill

1. One unit per independent piece of work; `write` stages for files, `review` for read-only reports on a frozen
   packet, `verdict` for a STATUS that `when_status` can test.
2. Measurable rules go in `check` (`check_section.sh -k .`, `check_allowance.py`, the shape and vocabulary checks of
   [`exposition-standards`](../../exposition-standards/SKILL.md)); what a reviewer must see measured goes in `build`.
3. Shared rules in a file named by `common`; reviewers end with the closing block that `require` and
   `require_last_block` test. `SET-ME` marks every value the user must supply.
4. Test: `rollout.py CONFIG --dry-run` renders every prompt (under `<workdir>/.dry-run/`); then run with
   `fake_agent.py` (in the repository's `tests/`) as every profile.

Configs here: the section cycle (a unit sets `w1_task`, `part_dir`, `unit_checks`; its `_vars_doc` lists the route-S
values), the fix-up and the revision round
([`rollout.section-cycle.example.json`](../assets/rollout.section-cycle.example.json),
[`rollout.fixup.example.json`](../assets/rollout.fixup.example.json),
[`rollout.revision.example.json`](../assets/rollout.revision.example.json)).

The layer judges no content: a passed `check` means a measured rule holds, a STATUS is a regex on a verdict line.
It edits no manuscript. Process groups and adoption assume Unix.
