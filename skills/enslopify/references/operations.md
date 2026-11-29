# Operations: launching agents, keeping work safe, publishing

The mathematics fails in interesting ways; the operations fail in boring ones, and cost as much. Each rule below
answers a failure that cost hours.

## Launching agents

- **Verify every launch.** After starting a headless agent, check within a minute that its log has a head, that the
  prompt it received is non-empty, and that it is reading the files you named. In campaign C an audit received an
  empty prompt because the launch script changed directory before reading a relative path; it ran to completion on
  nothing ([L47](lessons-learned.md#l47)). In writing-workflow, `preflight.py` checks prompt files, output paths
  and logs; `agent_cli.py --preflight` checks each profile's tool permissions.
- **Absolute paths in briefs,** and the brief file passed by absolute path.
- **One output file per agent,** named in the brief, with write permission for that file only. Read-only agents get
  read-only tools.
- **Quota and slots.** Check each account's remaining quota before a fan-out; keep a fixed number of writer and
  reviewer slots; run one heavy build at a time on a shared machine ([L34](lessons-learned.md#l34)).
- **Status files.** Each job writes a start line and an end line with its exit code; the orchestrator reads those,
  not the agent's own claim of completion ([L2](lessons-learned.md#l2)).

## Keeping work safe

- **Snapshot before every integration and every build that will be published** (`snapshot.sh` in writing-workflow):
  the source, the assembled file and the PDF, dated, outside the working tree, on a disk with space.
- **Frozen text is copied, never retyped.** The assembler pulls frozen statements from the frozen files at every
  build, so a writer's paraphrase never survives integration ([writing-workflow](../../writing-workflow/SKILL.md)).
- **Stage explicit paths.** Several sessions often share a repository. Never stage everything; never discard another
  session's files.

## Publishing to a branch the author reads

- **Publish without touching the shared working tree.** To push a draft to a branch that other sessions also use,
  build the commit with a temporary index (`GIT_INDEX_FILE`, `git read-tree`, `git update-index --add --cacheinfo`,
  `git write-tree`, `git commit-tree`) and push the commit, so that no checkout or stash disturbs work in progress.
- **The author's OK comes before every push** of a new draft, and of anything public. This is the one push rule;
  the pre-publication checklist of honest-publication says what to check before asking.
- **One PDF per milestone, named by milestone** (first, second, third draft), with the page count and the date in the
  commit message.

## Estimating time

Estimate each phase by throughput: the size of the work divided by the measured size and duration of a finished
comparable phase, adjusted for the number of agents running in parallel ([L44](lessons-learned.md#l44)). In campaign C,
the eight reading dossiers took about an hour; a simplification round about 40 minutes plus 15–30 minutes of audits; an
audit 8–20 minutes; a packet pipeline (writer, audit, revision) 1.5–2 hours; a first draft of about 100 pages, from
frozen statements, 3–5 hours of parallel writers; an extension, 3 hours. Agents' and orchestrators' unaided guesses were
several times too long.

## Overnight

Keep working through reversible steps; write the morning list as you go; adopt only within explicit pre-approvals;
never push a new kind of claim
([author decisions](author-decisions.md#overnight-mode-and-the-morning-list)).
