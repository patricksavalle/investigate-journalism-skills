# Eval harness

This repo already had two good test **protocols** and no machine to run them. Both
are local working files at the repo root, untracked by design (the root `.gitignore`
keeps only the skillset's top-level docs), so a fresh clone does not have them:

- `self-test.md` — a five-task functional probe. Grades whether the
  discipline mechanisms fire. Manual, one-shot, and explicitly "not a regression suite."
- `symmetric-adversarial-test.md` — a prior-inversion
  diff loop with a quantitative pass criterion (≥90% overlap in cited primary sources)
  and nothing that computes it.

This directory adds the missing parts: a mechanical scorer, a baseline, and the one
measurement neither protocol makes — **whether the same evidence produces the same
verdict twice**.

## Why reproducibility is the headline metric

`investigative-reasoning` states the failure itself: "two analysts on the same evidence
can produce radically different verdicts by counting the same motive-items as positive
evidence in one direction and as motive-only in the other." Phase 9's motive/execution
split is a patch on it.

Thresholds in these skills are dense where evidence is *rated* — source tiers, CoI
demotions, the evidence ladder, the flag count — and absent at the point of
**synthesis**. Nothing maps an evidence state to a verdict label. So the verdict rubrics
are rich and the mapping onto them is judgement. Reproducibility is how you find out how
much that costs.

## What the scorer checks

Expectations are derived from the `SKILL.md` files at runtime, not hardcoded — when a
skill's output template changes, the scorer follows it. Only genuinely non-derivable
facts live in `score.py` (verdict vocabularies, explicitly-optional sections), each with
a pointer to the SKILL.md text behind it.

| Command | Measures |
|---|---|
| `conformance` | Required sections from the skill's own template; warrant labels present; `(traced)` backed by a URL and access date and a Sources & Warrants section; Rule 10 requester references; whether the Self-Audit names specific phases rather than asserting symmetry flatly |
| `reproducibility` | Verdict-label agreement across N runs of one item — exact and adjacent |
| `symmetry` | Cited-source overlap and verdict distance across a prior-inverted pair, against `symmetric-adversarial-test.md`'s own ≥90% criterion |
| `severity` | Findings per severity, with `share_of_runs` — the stabler comparison, since a total is dominated by whichever single run decides to grade at all |
| `detection` | Which known faults each run actually found, against a per-item catalogue in [`faults.json`](faults.json). Prefer this to `severity` for peer-review items: it re-scores runs already on disk, and it measures a fact rather than a judgement |
| `catalogue` | How much of a skill's lookup table a run actually reached — the number that has to be taken *before* a table moves into `references/` |

```bash
python evals/score.py selftest
```

```bash
python evals/score.py conformance evals/runs/R1/1.md
```

```bash
python evals/score.py reproducibility evals/runs/R1/
```

```bash
python evals/score.py symmetry nordstream-A.md nordstream-B.md
```

```bash
python evals/score.py catalogue evals/runs/R3/ --catalogue io-patterns
```

The skill is inferred from the output's H1; pass `--skill` to override.

## Trigger accuracy

Ten skills with competing descriptions, and until now no instrument at all. The
real failure is not a skill failing to fire — it is a request landing on the
wrong sibling, which a per-skill boolean set cannot see. So
[`trigger-eval.json`](trigger-eval.json) records the intended **routing**: each
query names the skill that should win, or `null`.

```bash
python evals/trigger.py check
```

`trigger.py emit <skill>` projects the routing set down to the per-skill boolean
format Anthropic's description optimiser expects, treating every other skill's
positives as that skill's near-miss negatives — the pressure that stops a
widening description from quietly stealing its neighbour's triggers.

Optimise the descriptions as a set, never one at a time, for that reason.

## Running an item

1. Open a **fresh** session in the project root (no context carry-over between runs —
   shared context is what reproducibility is trying to measure).
2. Paste the item's input from [`items.md`](items.md).
3. Save the output verbatim to `evals/runs/<item-id>/<n>.md`.
4. Score.

`evals/runs/` is gitignored. Commit a scored summary, not the raw runs.

## Baseline, 2026-08-10

First sweep of the 11 repo artifacts the scorer can identify by H1:

| Metric | Result |
|---|---|
| Full section conformance | 1 of 11 (`mrna-transmission-first-principles.md`, on a 4-section template) |
| Best report-shaped conformance | 11 of 23 sections (`peer-review-lancet-hpv-mortality.md`) |
| Rule 10 requester references | 3 artifacts, 3 hits, **0 false positives on manual inspection** |
| `(traced)` with no URL anywhere in the document | `nordstream-A.md` (65 uses), `nordstream-B.md` (56 uses) |

Two caveats on reading that table. Most artifacts **predate the templates they are
scored against** — `zhu-2020-nejm-peer-review.md` is from 2026-05-25 and `peer-review`
is v1.2 aligned 2026-06-05 — so low section scores are largely vintage, not decay. And
conformance is a floor: it measures whether a report has the right shape, never whether
the analysis inside it is any good.

The `(traced)`-without-URL finding is not vintage. It is a live failure of the core rule
in the repo's two flagship symmetric-adversarial artifacts, and it makes the ≥90%
source-overlap criterion in `symmetric-adversarial-test.md` uncomputable for the pair it
was designed for.

## Parked branches

Changes that alter behaviour wait on a branch until a number says they should
land. Each carries a note registering its prediction *before* the run, plus
adopt/revert criteria, so the decision cannot be made by reading the result and
deciding afterwards what would have counted as success.

| Branch | Change | Note | Status |
|---|---|---|---|
| `stage-2b-causal-gate` | One causal-direction gate instead of four differing requirement sets | [`stage-2b-causal-gate.md`](https://github.com/patricksavalle/investigate-journalism-skills/blob/stage-2b-causal-gate/evals/stage-2b-causal-gate.md) | **Measured, not merged.** Safe — F1 3/3, R2 unchanged, R1 agreement rose 0.600→0.800 — but nothing it should improve improved: finding rate 0.375→0.350, and runs naming reverse causation went 3/5→2/5. Retry with a shorter gate |
| `stage-1-verdict-bridge` | Evidence-state floors on the verdict, keyed on observations rather than the reviewer's own gradings | [`stage-1-verdict-bridge.md`](https://github.com/patricksavalle/investigate-journalism-skills/blob/stage-1-verdict-bridge/evals/stage-1-verdict-bridge.md) | Unmeasured. R1 + R5 |
| tag `archive/stage-6-rules-8a-8c` | Rules 8a and 8c reach the four skills that implemented neither | [`stage-6-rules-8a-8c.md`](https://github.com/patricksavalle/investigate-journalism-skills/blob/archive/stage-6-rules-8a-8c/evals/stage-6-rules-8a-8c.md) | **Archived, never measured.** #7 covers 8a and 8c in all eight analytical skills with one shared line. Not in `main`: per-skill wording for `investigative-reasoning`, `osint-research`, `belief-revision` and `first-principles-thinking`. Revisit if an eval shows the shared line is too generic there |
| `stage-7-scope-ethics-row` | Scope Phase 6's reporting-defect default to the ethics statement | [`stage-7-scope-ethics-row.md`](https://github.com/patricksavalle/investigate-journalism-skills/blob/stage-7-scope-ethics-row/evals/stage-7-scope-ethics-row.md) | Unmeasured. Its original justification was retracted; re-justify on its own terms first |

The three remaining branches sit on `dc75b50` (2026-08-10), one or two commits
ahead of it. `main` has moved a long way since, so rebase a branch before
measuring or merging it.

The pattern comes from `rerun-2026-08-10.md`: a change that looked reasonable
went in, was measured, and came straight back out the same day. Branching first
makes that the normal case rather than an embarrassment. `stage-2b` is the first
branch to complete the loop without merging, which is the mechanism working.

**Measure against R5, not R1**, for anything touching `peer-review`. R1's paper is
well-calibrated, its expected detection rate is ~0.35, and three separate paid
comparisons against it this session returned "within noise". R5 sits at 0.743 with
four of seven questions unanimous.

## Running batches and checking skill changes

Run `python evals/run.py R1` (or the existing `sh evals/run.sh R1`).
The runner checks out one fixed HEAD per worker. Commit skill changes first
when measuring them with this runner. A batch publishes to a fresh directory
under `evals/runs/`; set `OUTDIR` to a new name for a rerun. The manifest
records the commit and each worker's outcome. Only complete batches contain
scoreable reports and a metadata table. A failed batch returns nonzero.
The agent must write the requested report; a chat acknowledgement is not evidence.

For a description change, run `python evals/replay_routes.py evals/runs/routes.json`.
This requires an authenticated Claude CLI and starts a fresh session per fixture
with the working skill tree. It observes native Skill tool calls in the first
turn, records expected and observed selections (including no skill), and
returns nonzero on any mismatch or execution error. Read mismatches before
changing descriptions; broadening one skill can steal a sibling's requests.

For quantitative or causal policy changes, run
`python evals/probe_handoff.py BASE_REF evals/runs/handoff.json`.
It runs the same fictional materials against the baseline and working skill
texts. Inspect the raw responses: both the investigation and article review
must flag the missing absolute context and reject the causal upgrade. The
paper verdict should assess the study; the article verdict should assess how
it was reported. The probe explicitly supplies the paper verdict to the
article reviewer; it checks use of that handoff, not autonomous dispatch.
These live checks consume model calls and are separate from CI.

First native replay (2026-12-17, Claude CLI 2.1.325): 18/22 first-turn
matches, zero execution errors. All eight no-skill cases matched. Case 6
selected intuitive-thinking (expected investigative-reasoning); cases 9, 13
and 14 selected no skill. This is one run per prompt, not a stable accuracy
estimate. No descriptions changed. On the synthetic handoff probe, both
`bdf92e5` and the working skills rejected the causal upgrade and flagged
missing counts. The new investigation explicitly listed the missing absolute
difference. One paired example does not establish a general improvement.

Routing follow-up (2026-12-17): after editing five skill descriptions, two
independent native replays each matched **22/22** with zero execution errors.
Cases 6, 9, 13 and 14 selected their intended skills both times; all eight
no-skill cases remained negative. The prompts and expected routes were unchanged.
These are repeat measurements on the tuning set, not a held-out accuracy estimate.

### Held-out routing check

[Held-out prompts](trigger-heldout.json) were written after the descriptions were
frozen. Expected routes were set before the first replay. The 22 new prompts
cover all ten skills (14 positive cases) and eight no-skill cases.
`python evals/trigger.py check` checks both sets and rejects normalized
duplicates across them; `emit` still uses only the tuning set.

Run each split to a fresh output file:

```sh
python evals/replay_routes.py --split tuning evals/runs/tuning-replay.json
python evals/replay_routes.py --split heldout evals/runs/heldout-replay.json
```

On 2026-12-17 both splits matched 22/22, with zero execution errors.
This was one first-turn observation per prompt. Keep the held-out expectations
fixed. If these cases guide later description edits, treat them as regression
cases and write another unseen set to measure generalization.

## What this harness does not do

- **It does not judge whether an analysis is correct.** It measures shape, warrant
  discipline, self-consistency, and symmetry. A perfectly conformant report can be
  wrong.
- **Two runs may share a blind spot.** `symmetric-adversarial-test.md` already names this
  limit: the loop catches agent-level bias, not corpus-level bias. Reproducibility
  inherits the same ceiling — high agreement can mean a stable method or a stable bias,
  and this harness cannot tell them apart.
