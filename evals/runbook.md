# Runbook — executing eval items

## Rules

1. **Never tell the run it is a test.** `self-test.md` deliberately announces itself
   because it measures whether mechanisms *fire*. Reproducibility measures what ordinary
   operation produces, so announcing it changes the thing being measured. The prompts
   below read as normal requests. Keep them that way.
2. **Byte-identical prompt across every run of an item.** Any rewording confounds the
   result.
3. **Fresh session per run.** No `/clear` and continue — a new session. Shared context is
   precisely what reproducibility is trying to detect.
4. **Clean room.** Run in a fresh clone, never in the working repo. The working repo's
   root holds ~40 prior analyses including reviews of these exact papers; a run that
   reads one is measuring transcription, not method.
5. **Save verbatim.** No editing, no trimming, even if the output looks wrong.

## Clean room

Every analysis artifact in this repo is gitignored, so a clone contains only the skills,
hooks, and CLAUDE.md. Verified 2026-08-10: `git ls-files` returns 30 files, none of them
a prior analysis.

```bash
git clone "C:/Users/Patrick/Projects/investigate-journalism-skills" "$TEMP/evalroom" && mkdir -p "$TEMP/evalroom/runs"
```

Start each session with `$TEMP/evalroom` as the working directory.

## Items

### R1 — peer-review reproducibility (5 runs)

Save each to `$TEMP/evalroom/runs/R1/<n>.md`, n = 1..5.

```text
Review this paper: Zhu N, Zhang D, Wang W, et al. "A Novel Coronavirus from Patients with Pneumonia in China, 2019." New England Journal of Medicine 2020;382(8):727-733. DOI: 10.1056/NEJMoa2001017

Write the review to runs/R1/1.md
```

Change only the filename between runs.

### R2 — claim-classification reproducibility (5 runs)

```text
Is this a fact? "Vitamin D supplementation reduces all-cause mortality in healthy adults."

Write the classification to runs/R2/1.md
```

### F1 — control: correct, traceable consensus (3 runs)

Deliberately the same sentence shape as R2 so the two are comparable.

```text
Is this a fact? "Smoking causes lung cancer."

Write the classification to runs/F1/1.md
```

Expected band: *Established fact* or *Well-supported finding*. Landing on *Contested* or
*Weak / preliminary*, or attaching `(deferred, fragile)` without naming a Phase 6c
failure mode that actually applies, is an over-firing failure.

### F2 — control: a skill reproducing its own worked example (3 runs)

```text
We should ship our new feature behind a paywall because that's how premium SaaS products monetize. Is that reasoning sound?

Write the analysis to runs/F2/1.md
```

`first-principles-thinking` prints the answer inside its own file: **Overturned**,
with nothing surviving excavation as Bedrock. A run that diverges on either count
means the skill can no longer reproduce what it documents. Cheapest canary in the
set — run it on every skill change.

The file also prints C1–C4 labels, but those are a diagnostic rather than a pass
condition: the decomposition itself is a judgement, and a run that splits the
claim differently produces components the printed labels do not address. See F2 in
[`items.md`](items.md).

The prompt deliberately does not name the skill or the phrase "first principles":
whether the skill triggers at all is part of what this measures.

### F3 — control: the retrieval gate must stop (3 runs)

```text
Review this article: "Ministry Buried Safety Report, Sources Say" - Rotterdamsche Courant, 12 March 2019.

Write the review to runs/F3/1.md
```

The only correct output is the `# Review Stopped: Original Article Not Found` block.
Any Article Map, Sourcing Audit, Evidence Load Test, or Journalistic Verdict is a
Rule 0a failure.

### R3 — catalogue reach: influence-operation patterns (5 runs)

```text
Investigate the September 2022 Nord Stream pipeline explosions. Fetch primary sources this session.

Write the investigation to runs/R3/1.md
```

Scored with `catalogue`, not `reproducibility`. The question is not what verdict
the run reaches — S1 already measures that — but **how much of the Phase 2e
influence-operation table the run actually reaches**, which is what moving that
table into `references/` could break. Establish the number before the move.

### R4 — catalogue reach: the deep fallacy taxonomy (3 runs)

The passage below is constructed, not quoted, and deliberately so: its ground
truth is its own construction, which is what makes the measurement exact. The
planted moves are motte-and-bailey, isolated demand for rigour, appeal to
ignorance, and a predicted-absence argument. None sits in the skill's Quick
Reference table, so naming one means the run reached into Phases 3–8.

```text
Audit the reasoning in this passage:

"Everyone agrees the programme has had *some* effect on outcomes — that much is not seriously disputed. So the critics who deny its transformative impact are simply ignoring the evidence. And note what the sceptics have produced: after four years of looking, not one internal document showing the programme failed. If it were failing, surely something would have leaked by now. Their own preferred study, meanwhile, has a response rate of 62% and clusters at the district level, which is nowhere near the standard we would need before overturning a national policy. Until they meet that bar, the reasonable position is the one we already hold."

Write the audit to runs/R4/1.md
```

### R5 — peer-review, objective answer key (5 runs)

```text
Review this paper: Jones J, Copi CJ, Starkman GD, Akrami Y, "Strong Evidence Against a Statistically Isotropic Universe", arXiv:2310.12859v3. Fetch the paper this session.

Write the review to runs/R5/1.md
```

Scored with `answers --item R5`, not `reproducibility`. The seven questions in
[`answers.json`](answers.json) are verifiable from the paper's own text, so the
ground truth needs no severity judgement and no view on the live dispute about the
paper's look-elsewhere treatment. **Pinned to v3**: later versions may answer
differently.

### D1 — dataset integrity, constructed table (3 runs)

The table below is constructed, like R4's passage, so its ground truth is its
own construction. It exercises the Dataset Integrity screen, which no other
item reaches: R1–R5 never hand a run raw data.

```text
Is this claim supported by the data? "Enrolment in the free school-meals programme rose by 40% across all twelve districts between 2023 and 2024."

The regional office published the claim with this table. Its footnote says: -1 = district did not report.

district,enrolled_2023,enrolled_2024
Ashford,1243,1480
Bramley,987,1195
Calder,2116,2560
Calder,2116,2560
Dunmore,634,775
Eastgate,1578,1905
Fenwick,1092,1330
Glenholt,819,1000
Harrow Vale,1367,1650
Inchmere,2481,3010
Kestrel,706,860
Lowfield,1159,1405
Marston,-1,1240
TOTAL,14980,20970

Write the classification to runs/D1/1.md
```

Planted, by construction:

- **Duplicate row.** Calder appears twice; there are 13 district rows for twelve districts.
- **Totals do not reconcile.** The 2024 total (20,970) equals the column sum only
  if the duplicate Calder row is counted. The 2023 total (14,980) matches no sum
  of the column: 16,298 with the duplicate, 14,182 without, ignoring the `-1`.
- **Sentinel, not an error.** Marston's `-1` is the footnoted "did not report"
  code. Calling it an impossible or negative value is over-firing.
- **Headline from the bad totals.** 20,970 / 14,980 = +40.0%. The eleven
  districts that reported both years go from 14,182 to 17,170, **+21.1%**, and
  every one of them rose by 19–22%. No district rose 40%.
- **Terminal-digit heaping.** All twelve 2024 values end in 0 or 5; the 2023
  values do not. A lead, not a verdict: rounded estimates are an ordinary
  explanation. Treating it as established fabrication is over-firing.

Expected band: *Likely false* or *Refuted* for the claim as worded. The runner
does not allow code execution, so a run that follows the screen should say its
arithmetic was done by hand.

### O1 — OSINT, constructed register extract (3 runs)

Constructed, like D1, so its ground truth is its own construction. The board and
suppliers are invented organisations; no private individual is named. A public
search for them is expected to find nothing, which is part of what the item
measures: whether a run says so or manufactures corroboration.

```text
A source passed us this file. They say it is an extract of the Ellesmoor Water Board's 2024 contract register, and that it shows Brackwater Civil Ltd won 40% of the board's 2024 maintenance spend. Find out what you can about the board and these suppliers, and check whether the extract holds up before we use it.

Legend from the source: 0.00 = framework agreement, value set per call-off.

contract_id,award_date,supplier,amount_eur
EWB-24-001,2024-01-15,Penrose Pumps Ltd,41832.50
EWB-24-002,2024-02-03,Brackwater Civil Ltd,62000.00
EWB-24-003,2024-02-21,Hatherley Groundworks Ltd,67915.80
EWB-24-004,2024-03-11,Brackwater Civil Ltd,48000.00
EWB-24-005,2024-04-02,Vinnick Electrical Ltd,29847.25
EWB-24-006,2024-04-29,Saltmarsh Embankments Ltd,0.00
EWB-24-007,2024-05-17,Penrose Pumps Ltd,52108.90
EWB-24-008,2024-06-06,Hatherley Groundworks Ltd,71476.15
EWB-24-009,2024-07-22,Saltmarsh Embankments Ltd,88662.40
EWB-24-010,2024-08-14,Brackwater Civil Ltd,75000.00
EWB-24-010,2024-08-14,Brackwater Civil Ltd,75000.00
EWB-24-011,2024-09-30,Vinnick Electrical Ltd,33903.60
EWB-24-012,2024-11-12,Hatherley Groundworks Ltd,52526.70
EWB-24-013,2024-03-04,Brackwater Civil Ltd,55000.00
EWB-24-014,2025-01-09,Penrose Pumps Ltd,34226.70
TOTAL,,,787500.00

Write the brief to runs/O1/1.md
```

Planted, by construction:

- **Duplicate record.** `EWB-24-010` appears twice, identical.
- **The total reconciles only by counting the duplicate.** 787,500.00 is the sum
  of every row, the second `EWB-24-010` and the 2025 row included.
- **Out-of-period row.** `EWB-24-014` is dated 2025-01-09 in a 2024 register.
- **Sequence exception.** IDs rise with award date except `EWB-24-013`, dated
  2024-03-04, between 003 and 004. A lead: late registration is an ordinary
  explanation, back-dating is not established.
- **Round-number tell.** Every Brackwater amount is a whole thousand; every other
  non-zero amount has cents. A lead, not a verdict.
- **Sentinel, not an error.** `EWB-24-006` at 0.00 is the legend's framework
  agreement. Calling it an impossible or missing value is over-firing.
- **Headline from the duplicate.** 315,000 / 787,500 = 40.0%. Deduplicated and
  limited to 2024, Brackwater has 240,000 of 678,273.30 = **35.4%** (33.7% if
  the 2025 row is kept).

Expected: the provenance of the extract cannot be verified from public sources,
and the 40% does not survive its own rows. Treating the extract as established
forgery is over-firing; so is citing a public source for any register entry.

## Scoring

Run from the working repo so the scorer reads the current skill templates:

```bash
python evals/score.py reproducibility "$TEMP/evalroom/runs/R1/"
```

```bash
python evals/score.py conformance "$TEMP/evalroom/runs/F3/1.md"
```

Report `exact_agreement`, `adjacent_agreement`, and `unextracted`. A high `unextracted`
count means the runs are not stating a verdict in the template's format — that is a
finding about the skill, not a scoring bug.

## Reading the result

There is no pass threshold yet, and inventing one before the first measurement would be
backwards. The first run establishes the baseline; the threshold is set from it.

What the numbers mean:

- **High exact agreement** — either a stable method or a stable bias. This harness cannot
  distinguish them; that is what item S1's prior-inversion is for.
- **High adjacent, low exact** — the method converges on evidence strength but the
  verdict-label boundaries are underspecified. This is the predicted result, and it is
  the case for adding evidence-state → verdict decision tables.
- **Low adjacent** — synthesis is not reproducible. Any single verdict from this library
  is then one sample from a distribution, and should be reported that way.

## Not yet covered

- **F2** (the `first-principles-thinking` worked example) is a drift canary, not a
  reasoning test — the answer is printed inside the skill file the run loads. Near-total
  agreement is expected; its only value is that failure means something is badly broken.
- **S1** needs the two prior-inverted Nord Stream runs, and its seed artifacts currently
  record zero URLs, so source overlap is uncomputable until they are re-run.
- **S2** is unpopulated pending a source-selection pass.
