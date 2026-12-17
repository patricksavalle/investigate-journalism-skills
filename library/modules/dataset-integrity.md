## Dataset Integrity And Statistical-Anomaly Screening

Run this screen when a raw dataset — CSV, table, dump, register extract, survey file, or supplementary data — is itself load-bearing evidence. The findings carry warrants exactly like any other empirical claim in the report. If only summary statistics are available, do not run the screen silently and do not infer that the underlying data is clean: state "raw data not inspected", and treat the reported numbers as the source's own claims unless a primary fetch of the data is possible.

The screen produces **leads, not verdicts**. A hit is labelled `(intuition — unwarranted)`: it may justify closer scrutiny, never a finding of error or fabrication on its own. For every hit, name at least one ordinary explanation and one disconfirming test before the hit can change any conclusion.

### 1. Read the data, not the description

- Inspect the file or table actually supplied; do not substitute the source's prose description of it.
- Record schema, types, row/column counts, encoding problems, parse failures, and what the field names claim each column is.

### 2. Integrity reconciliation

- Impossible values: negative counts, fractions where integers are required, values above a stated total, unit mismatches, dates outside the claimed period.
- Totals reconcile: column sums equal the stated column totals, row sums equal the stated row totals, subgroup counts add to the total, denominators match the population described.
- Duplicates and near duplicates: repeated rows, re-keyed copies, overlapping observations counted twice.
- Missing-data structure: are gaps scattered, or do they follow a pattern — one subgroup, one time window, one column, or exactly the values that would be inconvenient if present?

### 3. Distribution and shape sanity

- Check the observed distribution against the process claimed to generate it. State the expected shape before looking, so the data cannot select the expectation.
- Outliers and impossible jumps: values that break the measure's own scale, or a time series that leaps in a way the process cannot produce.
- Clustering or unnatural smoothness: too many identical values, too few round numbers, or sequences more regular than the generating process allows.

### 4. Digit and rounding tells

- First-digit distribution applies only to naturally spanning counts — populations, expenses, areas, sizes — that cross several orders of magnitude. It is a flag, not a fraud test; fixed-range assignments, small samples, and man-made ID schemes should not be screened this way.
- Last-digit and terminal-digit heaping for hand-entered or measured values: human-constructed columns often cluster on particular terminal digits or round numbers, where genuine instruments show a different rounding signature.
- Rounding reconciliation: reported means, totals, or rates that are incompatible with the precision of their inputs.

### 5. Fabrication and process tells

- Reused identical strings or value blocks where the process should produce variation.
- Suspicious replication of supposedly independent records.
- Sequence monotonicity where expected — timestamps, IDs, serial numbers — and unexplained exceptions to it.

### Output block

```text
Screened artifact:    [file or table + source + access date]
Rows / columns:       [...]
Checks run:           [1–5, with results]
Hits:                 [check + value + why it is unexpected]
Ordinary explanation: [per hit]
Disconfirming test:   [per hit]
Label:                [(intuition — unwarranted) unless a hit is later traced]
```

A verified data error is never inferred from the screen alone. Promote a hit only by tracing: compare it against the source's own record, a secondary independent copy, or a primary that discloses the true value. Until then the hit remains a hypothesis.