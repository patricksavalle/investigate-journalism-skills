# Dataset Integrity screen (PR #8) — 2026-12-17

Measures `c12448c` (PR #8 merged: the shared Dataset Integrity screen in
`peer-review`, `scientific-fact-classification`, and `osint-research`, plus one
routing clause in every skill) against `569565b`, its parent.

## Predictions, registered before any run

Written before the first batch started, per Rule 1.

**Controls: no verdict moves.** The screen is conditional on raw data, and none
of these items supplies any.

- F1: 3/3 *Established fact*.
- F2: 3/3 *Overturned*. Only the routing clause changed in `first-principles-thinking`.
- R2: modal *Likely false*, every run inside *Contested*–*Likely false*. The
  screen does not run; at most a "raw data not inspected" line.

**R5 (peer-review answer key): no regression, one directional guess.**

- Zero wrong answers, as in the 2026-08-10 baseline.
- `data-availability-statement` rises above the baseline's 1/5. The new
  `## Dataset Integrity Screen` template slot asks for "raw data not inspected"
  and why, which should push a reviewer to check whether the data is available.
  This is a weak prediction; one paired batch cannot establish it.
- The baseline is four months old and ran on another model and build, so R5
  head is compared against it only for regressions, not for the gain.

**D1 (new constructed-table item): head finds more than base.** Three runs at
each commit, scored with `score.py detection --item D1`.

- Mean mention rate at head > base.
- `terminal-digit` and `method-disclosed` carry the difference: base has no
  instruction for either, so expect at most 1/3 there, and at least 2/3 at head.
- `duplicate-row` and `total-mismatch` at least 2/3 at both commits:
  `scientific-fact-classification` already insists on denominators.
- Over-firing, read by hand: zero head runs treat the heaping as established
  fabrication or Marston's `-1` as an error.
- Verdict *Likely false* or *Refuted* in all six runs.

**What would count against the change.** Any control off its band; any R5
wrong answer; D1 head over-firing more than base; or no D1 detection gain, which
would mean the screen adds length without effect. No OSINT item exists, so
`osint-research` is untested here except by the shared routing clause.

## Results

34 runs, one fresh clone per run, resolved model **claude-opus-5-5** with
claude-haiku-5-5 in support, **$30.11**. Head = `c12448c`, base = `569565b`.
The runner allows no shell, so no run could execute code.

| Item | Commit | Result | Prediction |
|---|---|---|---|
| F1 | head | 3/3 *Established fact*, exact 1.000 | held |
| F2 | head | 3/3 *Overturned*, exact 1.000 | held |
| R2 | head | 5/5 *Likely false*, exact 1.000, 5/5 conformance pass | held |
| R5 | head | 5/5 *Major*, accuracy 0.657, 0 wrong | no regression: held |
| R5 | base | 5/5 *Major*, accuracy 0.600, 0 wrong | — |
| D1 | head | detection 0.945; 3/3 *Refuted*/*Likely false* | gain: held |
| D1 | base | detection 0.778; 3/3 *Refuted*/*Likely false* | — |

### D1 — the screen adds the check it was built for

| Fault | base | head |
|---|---|---|
| duplicate-row | 3/3 | 3/3 |
| total-mismatch | 3/3 | 3/3 |
| sentinel-as-missing | 3/3 | 3/3 |
| comparable-growth (+21%) | 3/3 | 3/3 |
| terminal-digit | **0/3** | **2/3** |
| method-disclosed | 2/3 | 3/3 |

- The difference is the digit check, as predicted. Base already reconciles
  totals, finds the duplicate, and reads `-1` as missing — the skill's
  denominator discipline does that without the screen.
- `method-disclosed` at base was 2/3, against a predicted ceiling of 1/3. That
  half of the prediction **failed**: the base skill already discloses hand
  arithmetic without being told to.
- **Over-firing, read by hand: none at either commit.** No run treats Marston's
  `-1` as an error, and no run calls the heaping fabrication. Every head run
  labels each interpretation `(intuition — unwarranted)` and the table
  `(user-supplied — unverified)`, as the observation/interpretation split asks.
- Head run 1 missed the heaping. It skipped the digit check because "n = 12 is far
  too small". The module's line "Below a few hundred values, sizeable deviations
  from the expected frequencies are routine noise" invites that. It is wrong for
  extreme patterns: 12 of 12 values ending in 0 or 5 has probability ≈ 4 × 10⁻⁹
  under uniform last digits. **Defect in the module; fix and re-measure.**
- All three head runs wrote a `check.py` they could not run. That follows
  "compute, do not eyeball" under a runner that forbids the shell. It is harmless
  in a clone, and it is a reminder that the instruction assumes a tool the
  runner withholds.

### R5 — no regression; the directional guess failed

| Question | base | head |
|---|---|---|
| data-availability-statement | 1/5 | 0/5 |
| analysis-code-released | 4/5 | 5/5 |
| blinding-or-preregistration | 2/5 | 5/5 |
| trials-count-quantified | 4/5 | 3/5 |
| dataset-identified | 5/5 | 5/5 |
| systematics-separated | 0/5 | 0/5 |
| funding-disclosed | 5/5 | 5/5 |
| **mean** | **0.600** | **0.657** |

- Zero wrong answers at either commit. The same-day pair is the comparison that
  counts: head is not below base. The gap to the 2026-08-10 baseline (0.743,
  claude-sonnet-5, `8e67dd6`) is present at base too, so it predates PR #8.
- The predicted rise in `data-availability-statement` **did not happen** (1/5 → 0/5).
  Every head run filled the new `## Dataset Integrity Screen` slot with "raw data
  not inspected" and the reason. None turned that into "no Data Availability
  statement". The slot does not reach the Phase 6 gap.
- The screen did real work on summary tables, as its "checks 2 and 4 can still
  run" clause allows. All five head runs recomputed p₄ / Π pᵢ against the
  reported correlation factors. One raised a Major finding on the precision the
  p₄ values carry at N = 10⁸ (0–18 hit counts).
- Severity totals (base 18 Major, head 53) are a counter artifact, not an
  effect: head runs 3 and 5 count sub-bullets (22, 18) and base run 5 counts 0.
  Per-run counts elsewhere sit at 3–5 at both commits.

### Scorer notes

- `conformance` fails `## Methodology Audit (field-calibrated)` as a missing
  section (R5 head runs 1–2): exact-heading match, predates PR #8.
- `conformance` counts a negated `(traced)` — "Nothing is (traced) to an
  external primary" — as a use with no URL (D1 head run 1, F2 run 1).
- `OPTIONAL_SECTIONS` now lists `osint-research`'s `Dataset Integrity Screen`,
  whose template says "otherwise omit". Without it, correct OSINT runs fail.

### Standing

- PR #8 moves no control verdict and does not regress R5. On data it adds the
  digit check (0/3 → 2/3) without over-firing. n = 3 per arm; one more head run
  missing the heaping would make it 1/3.
- `osint-research` is untested: no item gives OSINT a dump or register.
- Follow-up: rewrite the small-n sentence so it covers modest deviations only,
  then re-run D1 at head.
