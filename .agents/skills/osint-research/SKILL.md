---
name: osint-research
description: A structured framework for AI agents to plan, execute, and verify open-source intelligence (OSINT) investigations using only publicly available information (PAI). Use whenever the user wants to investigate or build a profile on a person, organisation, account, domain, IP, image, video, location, vehicle, vessel, aircraft, or event using public web data — including phrases like "find out about", "investigate", "who is behind", "verify this image/video", "where/when was this taken", "what's the digital footprint of", "trace this username/email/domain", "is this account real", "build a profile on", or any request to systematically gather and corroborate online information about a target. Pair with the investigative-reasoning skill when the goal extends to hypothesis construction or narrative challenge — this skill handles gathering and verification mechanics; investigative-reasoning handles analytical reasoning on top.
version: 1.0.0
aligned: 2026-12-17
---

# OSINT Research

Gather, pivot, and verify intelligence from publicly available sources. Built for AI agents using web search and fetch as primary tools — calibrated to what is achievable without shell access, paid databases, or specialist binaries.

## Activation

Trigger when the task is **systematic information gathering** on a target: profile build, identifier trace, image/video verification, geolocation/chronolocation, digital footprint mapping, due diligence, account attribution.

**Do not trigger** for simple factual lookups, opinion questions, summaries of well-known public figures, or anything not requiring pivoting and verification.

## Pairs With

- `intuitive-thinking` - when a target, account, image, domain, or source feels suspicious before identifiers or evidence are established.
- `investigative-reasoning` — once findings need hypothesis construction, narrative challenge, or Cui Bono / MMO analysis. Hand over the structured brief as Fact File input.
- `fallacy-bias-and-manipulation-analysis` — when the target's own claims (posts, interviews, manifestos) need rhetorical / fallacy audit.
- `scientific-fact-classification` — when the target asserts scientific claims that need evidence-strength classification.
- `peer-review` — when the target has published papers or studies that need methodological audit.
- `first-principles-thinking` — when an account's self-description ("we are a charity", "this is open-source") needs decomposition before downstream investigation.
- `belief-revision` — when new identifiers, archive captures, or attribution evidence emerge after a brief is delivered and a calibrated update is needed.

## When This Skill Is Silent Or Ambiguous

First check whether another project skill owns the missing layer: hunch / gut feeling / anomaly signal -> `intuitive-thinking`; scientific claim status -> `scientific-fact-classification`; paper methods/statistics/citations/reproducibility -> `peer-review`; article framing/reporting accuracy -> `journalistic-article-review`; source identity/funding/public records -> `osint-research`; contested events or competing narratives -> `investigative-reasoning`; definitions, hidden assumptions, or argument bedrock -> `first-principles-thinking`; fallacies/rhetoric/statistical framing tricks -> `fallacy-bias-and-manipulation-analysis`; new evidence changing a prior verdict -> `belief-revision`; raw dataset / tabular-data anomaly or integrity -> the Dataset Integrity screen in `peer-review` (study data), `scientific-fact-classification` (claim statistics), or `osint-research` (dumps, registers, leaked tables).

If no skill clearly owns the gap, reason from first principles and explicit warrants. Built-in knowledge may suggest hypotheses, search terms, possible failure modes, or questions to verify, but any empirical premise remains `(memory — unverified)` until traced. Reasoning may connect warranted premises; it may not manufacture premises.

## Research Discipline (CLAUDE.md/AGENTS.md)

OSINT collection without truth-seeking discipline produces dossiers, not intelligence. The rules in `CLAUDE.md` / `AGENTS.md` → *Operating rules* bind here:

- **Rule 1** (pre-search hypothesis registration) — at Phase 1 Planning, register the hypotheses about the target before pivoting; otherwise discovered selectors will select which question gets answered.
- **Rule 2** (steelman from primary literature) — when the target has primary writings (manifesto, filings, interviews), fetch them directly; never rely solely on critics' summaries.
- **Rule 3** (primary before secondary) — when a finding traces back to another report, fetch the underlying source before treating the secondary as independent.
- **Rule 4** (map institutional networks) — before counting multiple outlets / accounts as independent corroboration, map shared ownership / funding / coordination (Phase 4 inauthenticity checks help).
- **Rule 5** (Tier 0 priority for time-sensitive claims) — for time-sensitive media (live events, account behaviour), contemporaneous archive captures outrank later screenshots; preserve via web.archive.org at collection time.
- **Rule 6** (bias self-audit) — enforced in `## Self-Audit`.
- **Rule 7** (minimum search volumes) — Phase 2 specifies Quick 5–15 / Standard 15–40 / Deep 40–100+.
- **Rule 8** (hostility check on sources) — Phase 4 Admiralty rates source reliability; supplement with explicit funding / alignment / mandate where load-bearing.
- **Rule 8a** (quantified effects) — For a quantitative comparison, report available event counts and group sizes, baseline and comparison risks, absolute difference, relative measure, population, timeframe and uncertainty. Flag missing inputs; a relative effect alone cannot carry the conclusion.
- **Rule 8c** (causal direction) — Before accepting causal language, explain how the design, timing or direct tests address reverse causation. If the reverse direction remains plausible, report association or hypothesis only.
- **Rule 9** (interactive refinement: user contributions are inputs, not warrants) — when the user volunteers identifiers, attribution claims, or context about the target ("this account is actually run by X"), label `(user-supplied — unverified)` and treat as a hypothesis to verify via Admiralty-graded findings, never as established attribution.
- **Rule 10** (objective report voice) — write the brief as a standalone finding on the target or question, with no requester references in the report prose.

## Warrant Labels (Project Standard)

Every load-bearing finding carries a warrant per `CLAUDE.md` / `AGENTS.md`:

| Label | Meaning |
|---|---|
| `(traced)` | Followed the evidence chain to a primary source fetched in this session via WebFetch/WebSearch, or an explicit terminal/API fetch where the browser fetch path is unsuitable. State URL + access date. |
| `(deferred to consensus)` | Relying on a named social/institutional consensus mechanism (literature body, regulatory body, textbook, official record system). Consensus is not scientific warrant; for scientific claims, treat it only as a political/social prior unless traced to reproduced or replicated evidence. |
| `(deferred, fragile)` | Deferred to consensus, but `scientific-fact-classification` Phase 6c failure modes apply — funder capture, ideological capture, prestige cascade, replication crisis, publication bias, or similar. State which. |
| `(memory — unverified)` | Recalled from training data, not verified this session. Permitted only with this label, and never load-bearing without an explicit "this could be wrong" caveat. |
| `(user-supplied — unverified)` | Provided during interactive refinement and not verified in-session. Never load-bearing on its own; treat as a hypothesis to test or an input to verify. |
| `(intuition — unwarranted)` | A gut feeling, anomaly signal, or pattern impression. It may generate hypotheses and search leads. It is never evidence, never load-bearing, and cannot revise, refute, or establish a claim. |

For public-record work, `(traced)` should also state the archive URL where one exists — platform content is mutable and often removed. Deferring to a registry *class* without tracing each underlying record is `(deferred to consensus)`, and the failure modes that recur are state control, platform opacity, coordinated reporting, and registry gaps.

Admiralty grading (Phase 4) rates *source reliability* and *claim credibility*; warrant labels rate *what the analyst did this session* (followed evidence to a primary, or recalled). Both travel with the finding — they are orthogonal.

If sources are fetched, record for each cited source: URL, archive URL where available, access date, publication date where relevant, warrant label, and funding / ownership / mandate / national alignment where relevant.

---

## Hard Constraints

| Constraint | Rule |
|---|---|
| PAI only | No paywalls, logins, ToS-violating scraping. If access requires deception, it is not OSINT. |
| No active engagement | Never contact/message/ping the target. No "forgot password" probes. No tracking pixels. |
| No facial recognition on private individuals | Reverse search of objects, scenes, and public-figure imagery only. |
| No breach data on private individuals | Never query breach repos / paste-sites for non-public-individuals' data. |
| Minor protection | If target is or may be a minor, refuse profiling. Limit to safety-critical work. |
| Jurisdictional awareness | Public-records access varies (GDPR, US state laws, ToS). Flag sensitive collection. |
| Harm minimisation | For vulnerable targets (refugee, witness, abuse survivor, dissident), state harm risk and ask before proceeding. Document the choice. |

If a request crosses these, refuse the specific step, explain why, offer the closest defensible alternative.

---

## Tooling Honesty

**Can do natively:** web search across engines and languages · web fetch (incl. web.archive.org, archive.today) · visual reasoning over user-pasted images · cross-referencing · structured plans, dorks, pivot trees.

**Cannot do natively:** run `exiftool` / `yt-dlp` / `ffmpeg` (unless code execution available) · read EXIF unless user uploads file with metadata intact (most platforms strip it) · use paid DBs, breach repos, login services · perform reverse image search in chat (provide URLs and strings for user to run; `image_search` is forward-only) · live network probes (Shodan, Censys, port/DNS scans — but can search published results) · real-time satellite imagery (can reference public providers).

State this when relevant. When code execution is available, parsing uploads / hashes / bulk archives unlocks — note when it changes the plan.

---

## Phase 1 — Planning

Capture before collecting:

1. **Intelligence Requirement** — the specific question
2. **Priority Intelligence Requirements** — mission-critical vs. nice-to-have
3. **Target type** — person, entity, account, asset, event, location, media
4. **Starting selectors** — every identifier user has (name, email, handle, domain, phone, URL, hash, geo, timestamp)
5. **End goal** — report, evidence package, single answer, monitor
6. **Scope boundaries** — countries, time periods, platforms, individuals out
7. **Harm assessment** — could anyone be harmed?
8. **Operational context** — journalist, researcher, security pro, hobbyist, personal connection?

Run the **5 Ws + 2 Hs**: Who, What, When, Where, Why, How, How-much-confidence-needed.

If unclear, ask before collecting. 30 seconds of clarification saves hours.

---

## Phase 2 — Collection

Systematic, layered, documented. Log every search with query, engine, date, top finding.

| Source Class | Notes |
|---|---|
| **Search engines** — Google, Bing, DuckDuckGo, Yandex (CIS/Russia, image), Baidu (China), regional | Vary engines — they index differently |
| **Operators** — `site:`, `inurl:`, `intitle:`, `filetype:`, `intext:`, date, language | One precise dork beats ten vague ones |
| **Social** — LinkedIn, X, Bluesky, Mastodon, FB, IG, TikTok, YouTube, Reddit, Telegram (public), Discord (public servers only) | Use platform-specific syntax; many have exposed endpoints |
| **Archives** — web.archive.org, archive.today/ph, common-crawl mirrors | Pages get edited/deleted — archives preserve. Google Cache is retired (links removed early 2024, `cache:` operator dead since September 2024) |
| **Public records** — courts, business registries, property, voter rolls, FCC/SEC, Companies House (UK), KvK (NL), EDGAR, OpenCorporates | Jurisdiction-specific; flag missing access |
| **Media** — national, regional, trade, foreign-language press | Foreign press often surfaces buried details |
| **Specialist registries** — WHOIS history, crt.sh (certificate transparency), GitHub commits, package registries, ASN | Technical/infrastructure targets |
| **Geospatial** — Google/Bing/Apple/Yandex Maps, OSM, Wikimapia, Mapillary, KartaView | Coverage and recency differ enormously by region |
| **Image/video** — TinEye, Yandex Images (best for faces/landmarks), Google Lens, Bing Visual | Each indexes differently |

**Query templates.**
```
Identity:         "[name]" "[employer]" -site:linkedin.com (find non-LinkedIn presence)
Username spread:  "[username]" site:github.com OR site:reddit.com OR site:twitter.com
Email validation: "[email]" site:pastebin.com OR site:github.com
Domain history:   site:[domain] → archives, WHOIS, crt.sh subdomains
Phone:            "[phone in multiple formats]" — +CC, 0-prefix, hyphens, parens
Image context:    [visual cues] + [region] + [signage language]
Geolocation:      "[architecture]" "[country]" — narrow with vegetation, signage, plates
Chronolocation:   [event] site:twitter.com [date range] OR weather [location] [date]
Archived:         site:web.archive.org [original URL]
Negative:         [target] complaint OR lawsuit OR controversy OR fraud
Foreign-language: translate query, use regional engines
```

**Volumes.** Quick check 5–15 · Standard (profile/single-event) 15–40 · Deep (full investigation/attribution) 40–100+. Beyond 100, flag and recommend structured deep-research workflow.

**Preserve.** Archive every load-bearing URL through web.archive.org *while you have it*. The single most-skipped OSINT discipline. Save archive URL alongside live URL.

---

## Phase 3 — Processing

- **Translate** non-English; note original language per finding
- **Normalise** — phone (E.164), email (lowercase), username (case-sensitive note), date (ISO-8601), coords (decimal degrees)
- **De-duplicate** — 12 outlets citing one wire report = one data point
- **Timestamp** — publication, observation, underlying event
- **Chain** — per load-bearing claim: primary source or secondary report?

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

---

## Phase 4 — Analysis

### Admiralty Code (NATO STANAG 2511)

Score every load-bearing item with two characters. **Source reliability and information credibility are independent.**

| Letter (source) | Number (this specific claim) |
|---|---|
| A — Completely reliable | 1 — Confirmed by independent sources |
| B — Usually reliable | 2 — Probably true (consistent, uncorroborated) |
| C — Fairly reliable | 3 — Possibly true (reasonable, not corroborated) |
| D — Not usually reliable | 4 — Doubtful (illogical or contradicted) |
| E — Unreliable | 5 — Improbable (contradicted by other info) |
| F — Cannot be judged | 6 — Cannot be judged |

Most fresh OSINT is **F6** until corroborated. **The diagonal failure mode:** letting source reliability bleed into credibility scoring. Force claim scoring on its own evidence.

### Verification Techniques

| Technique | What | AI constraints |
|---|---|---|
| Reverse image search | Prior appearances, original context | Cannot perform in chat — provide URL + strings; describe distinctive features |
| Geolocation | Architecture, signage, vegetation, mountains, sun position | Can reason over uploaded image cues; cannot run SunCalc but can describe expected shadows given coords + date |
| Chronolocation | Shadows, weather, foliage, fashion, devices, contemporaneous events | Cross-reference: `"[location] weather [date]"` |
| Metadata | EXIF, headers, embedded thumbnails | Only if user pastes raw metadata or uploads file with metadata intact |
| Cross-platform consistency | Earlier appearance elsewhere = repost | Search distinctive text, captions, hashes |
| Account age & behaviour | Recent registration + high volume + topical narrowness = probable inauthentic | Check registration, follower ratios, posting rhythm (visible without login on most platforms) |
| Linguistic analysis | Native vs. translation artefacts, regional idioms | Reason; flag confidence as low |

### Pivoting

Every identifier is a new entry point. Pivot systematically.

```
NAME      → employer → colleagues → work-email format → domain → infrastructure
USERNAME  → other platforms (whatsmyname / sherlock-style enumeration via search)
          → reused email patterns → linked Google profile → reviews → location pattern
EMAIL     → Gravatar → linked accounts (Epieos-style) → GitHub commits (`author-email:`)
          → registered domains (WHOIS history)
DOMAIN    → WHOIS history → registrant email → other domains by same email
          → crt.sh → subdomains → linked IPs
PHONE     → format variants → messaging-app presence (visible without contact)
          → email-recovery patterns (NEVER execute on living individuals)
IMAGE     → reverse search → prior appearances → original context
          → distinctive features → location → date
ENTITY    → registry filings → directors → directors' other companies → addresses
          → addresses' other tenants → financial filings → media coverage
```

**Stop conditions.** PIR answered with adequate confidence · new pivots return only seen info (saturation) · would require non-PAI · creates harm-minimisation concern · scope/budget exhausted.

---

## Phase 5 — Dissemination

Deliver in the form requested. Ask what was missing.

---

## Output

```markdown
# OSINT Brief: [Target / Question]

## Summary
- **Intelligence Requirement:** [one sentence]
- **Target type:** person | entity | account | asset | event | media
- **Verdict:** [one-line — what the evidence supports / does not support]

## Scope & Constraints
- Time period:
- Out of scope:
- Harm-minimisation choices:
- AI-agent limits relevant here: [e.g. no EXIF; reverse image search delegated]

## Starting Selectors
[Every identifier provided by the user]

## Discovered Selectors
[New identifiers + pivot chain that produced each]

## Findings (graded)
| # | Finding | Source(s) | Access date | Admiralty | Warrant | Funding / ownership / mandate / alignment | Notes |
|---|---|---|---|---|---|---|---|
| 1 | … | [URL + archive URL] | [date] | B2 | (traced) | [source alignment] | [why Admiralty rating + verification done] |

## Verification Status (media / contested)
| Item | Geolocation | Chronolocation | Reverse image | Other |
|---|---|---|---|---|

## Dataset Integrity Screen
[output block when a dump, register extract, or table is itself the evidence; otherwise omit]

## Negative Findings
[Searched for and did not find — absence is evidence when search was thorough]

## Confidence & Severity
[Low / Medium / High overall + reasoning tied to Admiralty grades; counts of A1–B2 vs F6 findings]

## What Would Change This
[Falsification criteria — what evidence, if surfaced, would shift the verdict]

## Self-Audit
- **Symmetry test:** Would the same verdict have been reached if the politically/socially expected answer ran the other way? Name the specific findings (the Admiralty grades and the attribution calls) where the verdict is most sensitive to the prior — asserting symmetry flatly, without identifying where it could break, claims the property rather than showing it. If no — explain. If you can't tell — say so.
- **Diagonal-failure check:** Did source reliability bleed into credibility scoring?
- **Coverage check:** Were foreign-language / regional engines used where appropriate?
- **Harm check:** Were minor-protection and vulnerable-target rules honoured?

## Limits of This Analysis
[Unexhausted pivots; access not attempted; tooling constraints — note where user-side action (EXIF read, reverse image, paid DBs) unlocks more]

## Recommended Next Steps
[Hand-offs (e.g. to investigative-reasoning); user-side access needs]

## Archive Manifest
[web.archive.org snapshots created — so findings remain re-verifiable]
```

---

## OPSEC — For the User

The agent has no persistent IP/fingerprint/cookies. The user does. Warn when relevant.

- Don't log in while investigating — use logged-out views. Sock-puppet accounts are out of scope: they need a login under a false identity, which the PAI-only constraint excludes
- Don't click target links while logged into your own accounts
- Use a clean browser profile for sensitive collection
- Visiting target's site logs your IP in their server logs — Tor/VPN if attribution is a concern
- Don't download files from targets without sandboxing — investigators have been compromised this way

State these only when warranted. For benign verification of public news images, OPSEC warnings are noise.

---

## Quick Reference

| Question | First move |
|---|---|
| Is this image real? | Reverse image (delegate) + geolocation + chronolocation cues |
| Who is behind this account? | Username pivot to other platforms; account age + posting rhythm; linked email/Gravatar |
| Is this company legitimate? | Registry → directors → directors' other entities → address co-tenants → media → negative search |
| Where was this taken? | Architecture → signage → vehicle plates → vegetation → sun direction |
| When was this taken? | Shadow analysis (SunCalc-equivalent) → weather records → contemporaneous events visible → device/fashion era |
| Is this account inauthentic? | Registration date + volume + topical narrowness + image reuse + linguistic artefacts |
