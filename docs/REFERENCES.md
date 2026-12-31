# M0 educational reference inventory

Status: concept-stage bibliography, revision 0.1 (2026-12-31). This is a narrow source-selection record for [issue #3](https://github.com/aeroinvariant/aeroinvariant/issues/3), not a literature review, proof library, application, or release. Read the [scope](SCOPE.md) and [roadmap](ROADMAP.md) first.

## Selection checklist

Apply all of these criteria before adding or changing an entry:

- [ ] The exact topic and section serve generic undergraduate mathematical literacy, static synthetic-data interpretation, citation, reproducibility, or web accessibility.
- [ ] The author, publisher, title, edition/version, date, section locator and stable identifier or URL can be checked against the original publisher, author, university or standards body.
- [ ] The entry records the access date, access format, what was actually inspected, and any gaps (including format accessibility or mutable web content).
- [ ] The summary is original and short; cite rather than copy passages, figures, worked examples, exercises, code or data. Public access is not permission to redistribute. Check rights separately before any future reuse.
- [ ] State assumptions and limitations appropriate to the topic. Do not equate a citation, successful calculation or passing documentation check with a verified mathematical claim.
- [ ] Record the reason for selection and the allowed subsection; review scope and provenance again whenever the source edition, linked claim, data, or assumptions change.

If any criterion is unresolved, mark the entry pending and do not use it as evidence for a claim. A later independent reviewer must record their actual feedback and disposition; do not fabricate review or treat a bibliography entry as reviewer approval.

## Exclusion checklist

Reject an entry or proposed use if any apply:

- [ ] Operational aerospace, physical dynamics, feedback or flight control, stability or controllability design, guidance/navigation, vehicles, UAVs, satellites, spacecraft, propulsion, hardware specifications, targeting, military or other dual-use enabling material.
- [ ] Domain-specific models, technical specifications, implementation instructions, simulations, performance validation, or real-world deployment examples.
- [ ] Private, proprietary, employer, personally identifying or restricted material; copied third-party material or permissions that cannot be established for proposed reuse.
- [ ] Unverifiable source identity, unversioned claims without an identifiable source revision, unsupported novelty, proof, safety, certification or product claims.

The scope applies to the cited portion, not a blanket approval of an entire book, external website, its other chapters or linked material. Do not import external examples or assets.

## Inventory

The six candidate references below were checked against the identified first-party web pages on the stated dates (bibliographic metadata and topic/section, not full independent mathematical review). Access dates record that inspection, not an archival snapshot. Citation-only use is intended. Textbook sources are edition-specific but their online pages may change; re-check before relying on them. Each reference ID is stable within this inventory.

### REF-001 — Proofs and sets

- **Category:** proofs and sets
- **Citation:** Hammack, Richard. *Book of Proof*. Third edition; published by the author, 2018. Paperback ISBN 978-0-9894721-2-8.
- **Version:** 3rd edition (2018); the author-hosted PDF may be revised within that edition.
- **Source:** <https://richardhammack.github.io/BookOfProof/>
- **Locator:** Chapters 1 (sets), 2 (logic), 4 (direct proof), and 9 (disproof); introductory material only.
- **Access date:** 2026-12-31
- **Access:** Public author/publisher contents page with free PDF link; print is optional.
- **Summary:** Useful vocabulary for specifying what a statement assumes, reasoning about finite sets and distinguishing a proof from a counterexample.
- **Assumptions:** Elementary abstract mathematical objects; use original synthetic examples only.
- **Limitations:** Contents and edition metadata inspected; not every proof checked. Author notes that a WCAG-compliant version is planned; PDF accessibility was not assessed. Author lists restrictive reuse terms; no content is imported.
- **Verification:** Citation checked; no project claim or independent review established.

### REF-002 — Elementary matrices

- **Category:** matrices
- **Citation:** Abramson, Jay. *College Algebra 2e*. OpenStax, 2021.
- **Version:** 2nd edition, published 2021-12-21.
- **Source:** <https://openstax.org/books/college-algebra-2e/pages/7-5-matrices-and-matrix-operations>
- **Locator:** Section 7.5; basic notation and arithmetic on abstract number arrays only. Publisher citation metadata: [index](https://openstax.org/books/college-algebra-2e/pages/index).
- **Access date:** 2026-12-31
- **Access:** Public publisher HTML section and citation metadata.
- **Summary:** Supports reading matrix dimensions and understanding how basic arithmetic depends on compatible shapes.
- **Assumptions:** Small finite arrays of numbers without physical interpretation.
- **Limitations:** Section-level scope only; no applied examples or other chapters approved. Web content may change; accessibility not tested. Publisher reuse restrictions remain applicable.
- **Verification:** Citation checked; no project claim or independent review established.

### REF-003 — Static descriptive statistics

- **Category:** descriptive statistics
- **Citation:** Illowsky, Barbara, and Susan Dean. *Introductory Statistics 2e*. OpenStax, 2023.
- **Version:** 2nd edition, published 2023-12-13.
- **Source:** <https://openstax.org/books/introductory-statistics-2e/pages/2-introduction>
- **Locator:** Chapter 2 introduction; restrict use to static distributions, central tendency, spread and chart reading. Publisher citation metadata: [index](https://openstax.org/books/introductory-statistics-2e/pages/index).
- **Access date:** 2026-12-31
- **Access:** Public publisher HTML introduction and citation metadata.
- **Summary:** Helps readers interpret a small collection of values through numerical summaries and static visual displays.
- **Assumptions:** Synthetic, non-temporal observations; disclose sample size and the convention used for summaries or missing values.
- **Limitations:** Descriptive patterns alone cannot establish causality, generalize to populations or validate real systems. No external data or examples imported; publisher reuse restrictions apply. Accessibility not tested.
- **Verification:** Citation checked; no project claim or independent review established.

### REF-004 — Reproducibility

- **Category:** reproducibility
- **Citation:** National Academies of Sciences, Engineering, and Medicine. *Reproducibility and Replicability in Science*. National Academies Press, 2019. DOI 10.17226/25303.
- **Version:** 2019 consensus study report; May 2019 highlights.
- **Source:** <https://www.nationalacademies.org/projects/DBASSE-BBCSS-17-03/publication/25303>
- **Locator:** Publication metadata and [report highlights](https://nap.nationalacademies.org/resource/25303/R%26R.pdf), definitions of reproducibility and replicability.
- **Access date:** 2026-12-31
- **Access:** Public institutional publication page and highlights PDF.
- **Summary:** Motivates keeping an original result connected to the exact inputs and analysis context needed to revisit it, separately from repeating research with new observations.
- **Assumptions:** Apply only to transparent, local educational calculations and their documentation.
- **Limitations:** Highlights and publication record inspected, not the full report. Repeating a result does not establish that it is correct. No report text or diagrams copied; PDF accessibility not tested.
- **Verification:** Citation checked; no project claim or independent review established.

### REF-005 — Citation metadata

- **Category:** citation metadata
- **Citation:** DataCite Metadata Working Group. *DataCite Metadata Schema Documentation for the Publication and Citation of Research Data and Other Research Outputs*. DataCite e.V., 2024. DOI 10.14454/g8e5-6293.
- **Version:** 4.5, released 2024-01-22; deliberately pinned, not presented as latest.
- **Source:** <https://schema.datacite.org/meta/kernel-4.5/>
- **Locator:** Versioned documentation citation and release page; bibliographic identity only.
- **Access date:** 2026-12-31
- **Access:** Public standards-body HTML release page and documentation links.
- **Summary:** Provides a reference for recording the identity and version of research outputs rather than relying on a bare filename or changing link.
- **Assumptions:** Local bibliographic records; identifiers point to the source or artifact they actually describe.
- **Limitations:** Release page inspected; no schema implementation, conformance claim, DOI registration, external service or metadata transfer is proposed. No schema files or examples imported.
- **Verification:** Citation checked; no project claim or independent review established.

### REF-006 — Web accessibility

- **Category:** accessibility
- **Citation:** World Wide Web Consortium (W3C). *Web Content Accessibility Guidelines (WCAG) 2.2*. W3C Recommendation, 2024-12-12.
- **Version:** Dated 12 December 2024 Recommendation snapshot of WCAG 2.2.
- **Source:** <https://www.w3.org/TR/2024/REC-WCAG22-20241212/>
- **Locator:** Introduction and criteria relevant to text alternatives, keyboard access, color-independent meaning, and readable contrast (1.1.1, 2.1.1, 1.4.1, 1.4.3).
- **Access date:** 2026-12-31
- **Access:** Public versioned W3C HTML recommendation.
- **Summary:** Motivates conveying the same information in charts and accompanying text, with usable navigation and distinguishable labels.
- **Assumptions:** Browser-based educational documents and future static chart views; no operational interface.
- **Limitations:** Reference only; no current interface or accessibility conformance audit. Re-check relevant success criteria and errata at implementation and test with people and assistive technology.
- **Verification:** Citation checked; no project claim or independent review established.

## Claim and evidence record checklist

A future claim is a separate record, not an inventory entry. This is a documentation template only; no claim is asserted or proved by this inventory.

| Field | What to record |
| --- | --- |
| Claim ID and statement | Stable local ID and precise proposition or observation, with boundaries |
| Source ID and locator | REF ID, edition/version, exact subsection or page; note when inspected |
| Artifact version | Immutable revision or hash of the exact local example, data and method, when available |
| Assumptions | Definitions, domain, data origin, conventions, units if relevant, and limitations |
| Verification method and evidence | What was checked, by what method/tool version, input and expected output, dated result or link; distinguish test from proof |
| Status | Unresolved by default; checked mathematical claim, empirical observation, unresolved claim, or invalidated evidence |
| Independent review | Reviewer identity/role, date, exact revision and disposition only when genuinely received; otherwise pending |
| Invalidation | If source, artifact or assumptions change, record why old evidence no longer applies and require re-check before restoring status |

## Accessibility and reproducibility rationale

Keep references as descriptive links and consistent record headings. Future static charts should have equivalent readable tables or text, clear axis labels, adequate contrast, and distinctions beyond color; check keyboard and assistive-technology usability independently. A source being available on the web does not prove that its format is accessible.

Record exact source versions and locators rather than only titles, preserve synthetic artifact revisions and assumptions, and distinguish metadata checks from evidence checks. Review URLs and edition changes manually before adopting a reference for a claim; never silently update a citation's version. Repeating a local calculation is empirical evidence, not proof or external validation. A changed artifact or assumption invalidates evidence tied to the old version until it is rechecked.

## Review boundary

The repository's deterministic documentation check validates the inventory structure, required metadata, bibliography coverage and internal README link. It does not contact publishers, validate copyright permissions, verify a proof, audit accessibility or certify a release. The bibliography is intentionally small and non-exhaustive. Independent review of this inventory remains pending unless actual review evidence is recorded in the linked PR.
