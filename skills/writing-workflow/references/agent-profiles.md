# Agent profiles: command lines, models, permissions and quota

A profile is one way of running an agent: a command line, a model, a reasoning effort, a model family and the
permissions the command line grants. Field reference: [driver](driver.md#agent-profiles). Starting point:
[`agents.example.json`](../assets/agents.example.json).

## The arrangement that worked

In campaigns A and C the writers came from one model family and the reviewers from another, each reviewer in a
fresh context with read-only tools. **The writer and the reviewer of a packet come from different model families:** a
model that wrote a proof tends to confirm its own reading. The example writers run at extra-high effort for drafts
and revisions and at high effort for last fixes (`writer-high`). Give every profile a `family`: `rollout.py` refuses
a review stage whose profile has none, or whose reviewer is of the writer's family, unless the stage sets
`allow_same_family` (a warning in `progress.log`). `reviewer-strict` also demands the closing block and cuts progress
text ([reviews](reviews.md#common-rules)).

## Swapping the command line or the model

A command line can serve as an agent if it runs without interaction, takes the prompt on standard input or from a
file, and exits when done. A writer writes its files and may print anything; a reviewer prints its whole report on
standard output (`"stdout": "report"`).

- **Another model of the same CLI:** change `model` and `effort`, or add a profile with `"extends"`.
- **Another CLI:** write its `argv`; for one that reads a prompt file set `"stdin": "none"` and put `{{prompt_file}}`
  in `argv`. If it prints progress text before the answer, use its option that prints only the final message, or
  `report_start` or `strip_lines`. Copy the exact text it prints at a usage or rate limit into `fail_patterns`, and
  keep such phrases out of prompts. Check flags against `--help` of the installed version.

`agent_cli.py --list` and `rollout.py CONFIG --dry-run` print every command line.

## Least privilege

| role | needs | grant | deny |
|---|---|---|---|
| writer | read the manuscript, the spine, the authority; write its proposal; compile a standalone PDF | a sandbox whose writable root is the stage directory | writing anywhere else, version control, network |
| reviewer | read the packet and the authority; compare files; render pages | read tools, `grep`, `wc`, `diff`, `sqlite3 -readonly`, `pdfinfo`, `pdftotext`; add-dir for each directory outside its working directory | every tool that edits or writes, and shell commands that can write (`sed -i`, `python`, `sqlite3` without `-readonly`) |

Reviewers never need write permission; one denied a tool its prompt asks for answers without it, unmarked. A page
renderer such as `pdftoppm` writes images: allow it only with an output directory outside the packet.

A sandbox can block a tool the writer needs (a TeX installation that writes caches). A writer run with the sandbox
bypassed (`writer-unsandboxed`) is **not confined**: `protect` hashes the canonical manuscript, the frozen spine, the
style file and the authority's sources before and after the job, so a change there fails the job and stops the run
(change detection after the fact, not enforcement; a write elsewhere or a read of a secret is not seen). `protect`
cannot tell who made a change, so the editor integrates between runs; build products belong in `protect_exclude`.

## Quota and concurrency

**Concurrency is a decision about quota** ([L55](../../enslopify/references/lessons-learned.md#l55)). In campaign B
fourteen strong agents at once exhausted a session's quota; the author then fixed a cheaper strong model for
subagents, no nested agents, and waves of at most three.

- Before the first fan-out the profiles state, **for each role, the model, the effort and the number of concurrent
  agents** (`limits` of the rollout config); the author approves them. Note the approval and its date in the profile.
- Size each wave to the quota, not to the number of sections. No agent starts agents of its own. Unattended batches
  run on capacity that cannot run out ([L47](../../enslopify/references/lessons-learned.md#l47)).
- A quota message stops that profile for the run without a retry; other profiles go on. After the reset run the
  same command again: finished stages are skipped, running agents adopted. Overnight, record the stop and the
  restart in the morning list.

## Preflight and launch verification

Two preflights, never confused. **`agent_cli.py --preflight` checks permissions** and nothing else. **`preflight.py`
checks the launch**: prompt paths and text, output paths, logs. Reviewer permissions fail silently: a reviewer that
cannot query a database still answers, and nothing marks the answer as incomplete
([L22](../../enslopify/references/lessons-learned.md#l22)). Before each round test every profile as configured:

```
agent_cli.py --agents agents.json --profile reviewer --cwd <a stage directory> --preflight \
  --read <a source file> --read <a file of the manuscript> \
  --run "sqlite3 -readonly <graph.sqlite> 'select count(*) from nodes where used = 1'"
```

The agent prints the first line of each file and the output of each command, which the script compares with the
truth; it must fail to create a file (`--write-test denied`, the default for report profiles) or succeed
(`allowed`, the default for writers). Pass `--var read_dirs=...` when the profile uses `{{read_dirs}}`. A failed
preflight is fixed in the profile, not in the prompt.

Then verify the launch itself ([L47](../../enslopify/references/lessons-learned.md#l47)): before every fan-out
`preflight.py` checks each job's absolute prompt path, the prompt's length and unresolved placeholders, the output
directory and that the output does not exist yet; within a minute of launching, `preflight.py --check-logs --wait 60`
checks that every log is non-empty (not that the agent can do anything). In campaign C an audit launched with an empty
prompt (a relative path read after a change of directory) ran to the end and reported on nothing.
