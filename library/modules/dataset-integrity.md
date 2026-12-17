## Dataset Integrity And Statistical-Anomaly Screening

Run this screen when a raw dataset — CSV, table, dump, register extract, survey file, or supplementary data — is itself load-bearing evidence. If only summary statistics are available, state "raw data not inspected" and do not infer that the underlying data is clean; checks 2 (totals) and 4 (rounding reconciliation) can still run on the reported tables, and the reported numbers remain the source's own claims.

The screen produces **leads, not verdicts**. Keep two layers apart:

- **Observation** — what the artifact contains, recomputed (a column sum, a digit frequency, a duplicate count). It carries the artifact's warrant: `(traced)` when the file was fetched in-session with URL + access date, `(user-supplied — unverified)` when it was handed over.
- **Interpretation** — what a hit means: entry error, coding convention, manipulation, fabrication. Label it `(intuition — unwarranted)`. Name at least one ordinary explanation and one disconfirming test before it can change any conclusion.

**Compute, do not eyeball.** Sums, counts, duplicate detection, and digit frequencies are run with code where a tool is available, and the command is recorded so the check can be reproduced. Reading a table and doing the arithmetic in prose is not a check. If no code execution is available, say which checks were done by hand and on how many rows.

### 1. Read the data, not the description

- Inspect the file or table actually supplied; do not substitute the source's prose description of it.
- Record schema, types, row/column counts, encoding problems, parse failures, and what the field names claim each column is. If only part of the file was inspected, state which part.

### 2. Integrity reconciliation

- Impossible values: negative counts, fractions where integers are required, values above a stated total, unit mismatches, dates outside the claimed period. Check the codebook first — sentinel codes such as -1 or 999 for "missing" are conventions, not errors.
- Totals reconcile: column sums equal the stated column totals, row sums equal the stated row totals, subgroup counts add to the total, denominators match the population described.
- Duplicates and near duplicates: repeated rows, re-keyed copies, overlapping observations counted twice.
- Missing-data structure: are gaps scattered, or do they follow a pattern — one subgroup, one time window, one column, or exactly the values that would be inconvenient if present?

### 3. Distribution and shape sanity

- Check the observed distribution against the process claimed to generate it. State the expected shape before looking, so the data cannot select the expectation.
- Outliers and impossible jumps: values that break the measure's own scale, or a time series that leaps in a way the process cannot produce.
- Clustering or unnatural smoothness: too many identical values, too few round numbers, or sequences more regular than the generating process allows.

### 4. Digit and rounding tells

- First-digit (Benford) distribution applies only to naturally spanning counts — populations, expenses, areas, sizes — that cross several orders of magnitude. It is a flag, not a fraud test; fixed-range assignments, small samples, and man-made ID schemes should not be screened this way.
- Terminal-digit heaping in hand-entered or measured values: human-recorded columns often cluster on 0 and 5 or on round numbers, while the last digits of values recorded with spare precision should be near-uniform.
- Rounding reconciliation: reported means, totals, or rates that are incompatible with the precision of their inputs — for example, a mean of integer responses that no whole-number total for the stated n can produce.
- State n and the test used for every digit check. Small samples make modest deviations routine noise, not extreme ones: when nearly every value ends in 0 or 5, compute how likely that is under the expected distribution instead of skipping the check.

### 5. Fabrication and process tells

- Reused identical strings or value blocks where the process should produce variation.
- Suspicious replication of supposedly independent records.
- Sequence monotonicity where expected — timestamps, IDs, serial numbers — and unexplained exceptions to it.

### Output block

```text
Screened artifact:    [file or table + source + access date + artifact warrant]
Rows / columns:       [... ; part inspected, if not all]
Method:               [code/command, or "by hand" + rows covered]
Checks run:           [1–5, with results; checks skipped and why]
Hits:                 [check + value + why it is unexpected]
Ordinary explanation: [per hit]
Disconfirming test:   [per hit]
Interpretation label: [(intuition — unwarranted) unless a hit is later traced]
```

A data error, manipulation, or fabrication is never inferred from the screen alone. Promote an interpretation only by tracing: the source's codebook or correction notice, an independent copy of the same records, or a primary that discloses the true value. Until then the interpretation remains a hypothesis.
