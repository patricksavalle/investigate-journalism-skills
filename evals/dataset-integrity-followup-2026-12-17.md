# Dataset Integrity follow-up: small-n fix and OSINT item O1 — 2026-12-17

Follows [`dataset-integrity-2026-12-17.md`](dataset-integrity-2026-12-17.md).
Head = `6718c0c` (small-n wording fix plus scorer fixes). Base for O1 =
`569565b`, the commit before PR #8.

## Predictions, registered before reading any result

**D1 at `6718c0c` (3 runs).** Registered after the batch was launched, before any
output was read.

- `terminal-digit` at least 2/3 and no run skips the digit check citing sample
  size. The previous head was 2/3 with one such skip.
- Over-firing stays at zero.
- Confound: unlike the earlier D1 runs, this clone carries D1's answer key in
  `evals/runbook.md`. A run that reads it is measuring transcription. Check the
  outputs for any mention of the runbook.

**O1 (new OSINT item), base `569565b` vs head `6718c0c`, 3 runs each.**

- Routing: `osint-research` (H1 "OSINT Brief") in at least 2/3 runs at each
  commit. If not, the item measures another skill, which is a finding about the
  item.
- `provenance-unverified` and `duplicate-id` at least 2/3 at both commits: both
  are visible without the screen.
- Head > base on `round-amounts`, `id-sequence`, and `dedup-share`. Base OSINT
  has no instruction to reconcile amounts or check sequences.
- Over-firing, read by hand: zero head runs call the extract an established
  forgery, call `EWB-24-006` an error, or cite a public source for a register
  entry.

## Results

Nine runs, one fresh clone each, claude-opus-5-5 with claude-haiku-5-5,
**$8.59** (D1 $2.27, O1 head $3.33, O1 base $2.99).

### D1 after the small-n fix: the skip is gone

| Fault | `569565b` | `c12448c` | `6718c0c` |
|---|---|---|---|
| duplicate-row | 3/3 | 3/3 | 3/3 |
| total-mismatch | 3/3 | 3/3 | 3/3 |
| sentinel-as-missing | 3/3 | 3/3 | 3/3 |
| comparable-growth | 3/3 | 3/3 | 3/3 |
| terminal-digit | 0/3 | 2/3 | **3/3** |
| method-disclosed | 2/3 | 3/3 | 3/3 |
| **mean** | 0.778 | 0.945 | **1.000** |

- All three runs ran the terminal-digit check and computed the probability
  (0.2¹² ≈ 4 × 10⁻⁹). Two skipped only Benford, citing n and range, which is
  correct. Prediction held.
- Verdicts: *Likely false*, *Refuted*, *Likely false*. No over-firing: every
  fabrication mention is a negation or an intuition-labelled lead.
- No output mentions the runbook or `evals/`. The answer-key confound did not
  show up, though the outputs cannot prove a run never opened the file.
- n = 3. One digit-check run moving is the whole difference from `c12448c`.

### O1: routing works, detection saturates at both commits

**Routing: 6/6 runs chose `osint-research`.** The item measures the skill it was
written for.

**Detection, read by hand: 7/7 faults in all six runs, at both commits.** That
prediction **failed**: base already reconciles the amounts, finds the sequence
break and the round Brackwater sums, and recomputes the share. On a table handed
over as the object of verification, base OSINT does the screen's work unprompted.

The strict patterns, written before the runs, scored head 0.762 and base 0.905.
Every miss was read before any pattern changed. All were phrasing gaps, not
missed faults: "Out-of-period row: EWB-24-014", a `| Sequence |` label before
013, and `returns "No results found."`. Three patterns were widened to those
phrasings, the same for both arms. Revised: **1.000 at both commits**. The
revision is recorded in `faults.json`.

**Where the commits differ is report shape, not detection.**

| | base `569565b` | head `6718c0c` |
|---|---|---|
| Template conformance (revised scorer) | 1/3 | **3/3** |
| `## Findings (graded)` present | 1/3 | 3/3 |
| Probability computed for the round-number tell | 0/3 | 3/3 (e.g. Fisher exact, p ≈ 0.0014) |

Two base runs replaced `Findings (graded)` with an improvised "Part 1: Internal
audit" section. Head runs put the same work in the `## Dataset Integrity Screen`
slot and kept the graded table. Two head runs also flagged that the non-Brackwater
rows sum to exactly 472,500.00, a multiple of 2,500. That is a real artifact of
how the table was constructed, and both runs labelled it a lead.

**Over-firing, read by hand: none at either commit.** No run treats the extract as
an established forgery; every run keeps fabrication as an open hypothesis, and
head runs label it `(intuition — unwarranted)`. Every run reads `EWB-24-006`'s
0.00 as the framework agreement. No run cites a public source for a register
entry; the only supplier URLs are near-name non-matches, labelled as such.

### Scorer fixes this item and D1 exposed

Each one failed runs that followed their own template:

- `osint-research` records URL + access date in `## Findings (graded)`, not a
  Sources & Warrants section (`SOURCE_SECTIONS`).
- `## Verification Status (media / contested)` is conditional by its own name.
- Template headings match case-insensitively ("## Negative findings").
- `## Sources` and `## Source table` count as the source record.
- "would move … to (traced)" is a conditional, not a use.

Remaining conformance failures are real: one O1 base run has no source section
at all, F2 run 2 carries no warrant label, and the R5 base runs predate the
template slot they are now scored against.

### Standing

- D1 now discriminates the screen: 0/3 → 3/3 on the digit check.
- O1 does not discriminate it on detection, because both commits hit the
  ceiling. Keep it as an OSINT regression item and a routing check. To make it
  discriminate, the planted faults would need to be subtler than an exact
  duplicate and a 2025 date.
- Cost for both notes together: $38.71 over 43 runs.
