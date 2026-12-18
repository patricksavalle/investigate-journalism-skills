# Changelog

## v1.1.0 — 2026-12-18

Fixes from a review of v1.0.0. No new skills; no change to the skill set or layout.

### Fixed

- `osint-research`: OPSEC no longer suggests sock-puppet accounts, which the
  PAI-only constraint excludes. Google Cache dropped from the archive list; it is
  retired.
- `investigative-reasoning`, `fallacy-bias-and-manipulation-analysis`,
  `scientific-fact-classification`, `belief-revision`: "Trigger only when
  explicitly requested" replaced by "Trigger on requests such as", matching the
  descriptions and the routing sets.
- `investigative-reasoning`: MSM demotion and the geopolitical witness rule are
  now checks earned per source (show the edge to the official node), not verdicts
  on a source class. The memory warning no longer asserts a direction of
  training-data bias. The flag count is labelled a rule of thumb.
- `belief-revision`: the revised claim carries the warrant of the evidence that
  now supports it; "lower of the two" gave a traced confirmation a memory label.
  Unverified input that moves nothing now yields Confirmed at unchanged
  confidence, not Refined.
- `journalistic-article-review`: the retrieval gate is Rule 0a, as in
  `AGENTS.md`.
- `scientific-fact-classification`: Phase 7b lists `(intuition — unwarranted)`.
- Stop hooks: any `web_search` / `web_fetch` tool counts as a source fetch, by
  name pattern (`openrouter_web_search`, MCP fetch tools). The Codex hook also
  reads the shell tool's `command` argument and keeps calls whose arguments do
  not parse. Regression cases pin both directions.
- `evals/README.md`: no dead links to untracked local files or parked-branch
  notes.

## v1.0.0 — 2026-12-17

First tagged release. Earlier installs were untagged snapshots of `main`.

### Skills

Ten skills, each standalone, mirrored byte-for-byte in `.claude/skills/` and
`.agents/skills/`:

- Eight analytical skills: `belief-revision`, `fallacy-bias-and-manipulation-analysis`,
  `first-principles-thinking`, `investigative-reasoning`,
  `journalistic-article-review`, `osint-research`, `peer-review`,
  `scientific-fact-classification`.
- `intuitive-thinking`: a Phase 0 hunch register that hands off to an analytical skill.
- `publisher-nl`: turns a finished, warrant-labelled analysis into a Dutch article.
  It does no research.

Every skill now carries `version: 1.0.0`. The per-skill numbers that existed
before (0.3 to 1.2) and their May–June `aligned` dates had stopped tracking the
content, so they are replaced by one release version.

### Discipline built into every analytical skill

- Six warrant labels: `(traced)`, `(deferred to consensus)`, `(deferred, fragile)`,
  `(memory — unverified)`, `(user-supplied — unverified)`, `(intuition — unwarranted)`.
- Rules 1–10 from `CLAUDE.md`, including quantified effects (8a), route before
  fallback (8b), and causal direction (8c) in all eight analytical skills (#7).
- One routing block, identical across all skills, `CLAUDE.md` and `AGENTS.md`.
- `journalistic-article-review` stops unless the original article was inspected
  in-session.
- Dataset Integrity screen in `peer-review`, `scientific-fact-classification` and
  `osint-research`. Its hits are leads, never verdicts. Observations carry the
  artifact's warrant; interpretations stay `(intuition — unwarranted)` (#8, #11).

### Tooling

- `library/` holds each shared text once. `scripts/build-skills.py` generates both
  skill trees from it.
- `scripts/validate-skills.py` checks names, references, mirrors, README index,
  warrant labels, the routing block, generated files, and (new) that every skill
  carries the version in `VERSION`.
- Stop hooks for Claude Code (`.claude/hooks/`) and Codex (`.codex/hooks/`) block
  analysis-shaped output from a turn that fetched nothing. The Codex hook now
  recognises wrapped tool calls (#9).
- Eval harness in `evals/`:
  - `score.py`: conformance, reproducibility, symmetry, severity, detection,
    answer key, catalogue reach.
  - `run.py`: batch runner, one pinned commit and fresh clone per run.
  - `replay_routes.py`: first-turn routing replays, with tuning and held-out sets.
  - `probe_handoff.py`: paper-to-article handoff probe.
  - Items R1–R5, F1–F3, S1, D1 (dataset integrity), O1 (OSINT register extract).
- CI runs the validator, runner test, scorer self-test, hook preflight, and
  routing-set check.

### Measured for this release

All runs on 2026-12-17, claude-opus-5-5. Details in
`evals/dataset-integrity-2026-12-17.md` and
`evals/dataset-integrity-followup-2026-12-17.md`.

| Item | Result |
|---|---|
| F1 control | 3/3 *Established fact* |
| F2 control | 3/3 *Overturned* |
| R2 | 5/5 *Likely false* |
| R5 answer key | 0.657, zero wrong answers |
| D1 dataset integrity | all 6 planted faults in 3/3 runs; digit check 0/3 before the screen |
| O1 OSINT extract | all 7 planted faults in 3/3 runs; routed to `osint-research` 6/6 |
| Routing replay (#7) | 22/22 tuning, 22/22 held-out |

### Known limits

- `peer-review` rarely flags a missing Data Availability statement: R5 0/5 on
  2026-12-17, 1/5 on 2026-08-10. Systematics-vs-statistics separation is 0/5.
- O1 does not show the dataset screen's effect: the commit before the screen
  also scores 1.000.
- Samples are small: 3–5 runs per item, one replay per routing prompt.
- Unmerged experiments stay on parked branches: `stage-1-verdict-bridge`,
  `stage-2b-causal-gate`, `stage-7-scope-ethics-row`. `stage-6-rules-8a-8c` is
  superseded by #7.
- Hook enforcement depends on the runtime. `.agents/skills/` has no hooks of its own.
- The evals measure shape, warrant discipline, consistency and detection of
  planted faults. They do not judge whether an analysis is correct.
