# M1 static reference workspace mockups

**Concept only, revision 0.1 — 2026-12-31.** [Issue #4](https://github.com/aeroinvariant/aeroinvariant/issues/4). These original, self-contained static SVG illustrations describe a possible local educational reading workspace; they are not a functional application. No control is interactive, and no computation, data import, service, or deployment is provided. Follow the [scope](SCOPE.md), [roadmap](ROADMAP.md), and [reference inventory](REFERENCES.md).

## Desktop concept

![Desktop static concept: three columns containing a six-item reference library, reading area with chart and matching table, and citation plus unresolved evidence note.](mockups/workspace-desktop.svg)

[Open the desktop SVG (1440 × 960)](mockups/workspace-desktop.svg).

## Mobile concept

![Mobile static concept: vertically ordered library, reading area, chart, matching table, and citation plus unresolved evidence note.](mockups/workspace-mobile.svg)

[Open the mobile SVG (390 × 1760; full scroll length)](mockups/workspace-mobile.svg).

Both drawings show the same content in different arrangements. The larger yellow outline portrays keyboard focus on the proposed skip link; the selected library item has a border, heavier text, a stripe, and the word “Selected.” These are drawn states, not functioning controls. The source link is also illustrative; the actual citation is available below.

## Information hierarchy and responsive layout plan

- The proposed page header identifies the workspace and clearly labels its concept status. A library navigation region lists six candidate educational references by stable ID and topic, with REF-003 selected.
- The main reading area has one descriptive page heading. Chart and equivalent table are related, consecutively ordered sections; the table can be read independently of the image.
- A labeled complementary reference and evidence region distinguishes a reading citation from the origin of the invented illustration. It shows the edition, locator, date, illustration revision, assumptions, unresolved status, and pending independent review.
- **Wide (1200 CSS px and above):** persistent library, reading column, and reference/evidence column. Long labels can wrap; the main column is not sacrificed to fixed sidebar widths.
- **Medium (768–1199 CSS px):** library beside reading, with the reference/evidence region following the chart and table in the reading column.
- **Narrow (below 768 CSS px):** one vertically scrolling column in the order header, library, main reading, equivalent table, reference/evidence, and limitation note. No horizontal page scroll should be needed; preserve wording, allow text wrapping, and keep table labels/values aligned. At narrower sizes or increased text size, stack or wrap content rather than reducing legibility.
- These are proposed layout behaviors, not an implemented breakpoint system; the committed SVGs are fixed-size examples, not responsive documents.

## Keyboard navigation and focus order

Use semantic header, navigation (named Library), main, complementary content, and footer landmarks in a future interface. A single main heading and nested section headings would provide orientation. Keep natural reading order identical at every breakpoint and do not use positive tab indices.

| Focus step | Proposed destination and behavior |
| --- | --- |
| 1 | Skip to reading area — first focusable link; activating it moves focus to the main heading and scrolls it into view without hiding it. |
| 2–7 | Library links REF-001 through REF-006, in the depicted order. Mark the current reference programmatically (for example, aria-current) and visibly with the word Selected. Activating a link would update the reading heading and move focus to it, with orientation preserved. |
| 8 | Read citation record — the reference/evidence region's descriptive link to the corresponding bibliography entry. No internal data is transmitted. |

Tab and Shift+Tab would navigate in natural order; Enter would activate native links. The main heading is a programmatic focus destination, not an extra tab stop. Chart bars, axis labels, status badges and static table cells are informational and are not tab stops. A screen reader should encounter the chart's short text alternative and semantically marked-up table, and then the reference/evidence region. No hidden keyboard traps, custom shortcuts or hover-only information are planned. If a link is activated, focus must remain visible; when returning to the library, restore focus to the current reference. Use generous visible target sizes (aim for at least 44 CSS px), a conspicuous focus outline distinct from selection, and no reliance on color alone. Keyboard and assistive-technology behavior must be tested on a future real interface; none is implemented here.

## Equivalent chart text and table

**Invented group values.** Group A: 4; Group B: 7; Group C: 2; Group D: 5. Four arbitrary labels with unitless, non-temporal values; not measurements, time series, or results from research. All bars share a zero baseline and the same visual scale (0–8); their values are printed directly alongside them. The labels, printed values, and matching text and table communicate meaning without needing to distinguish colors.

| Label | Value (unitless) |
| --- | ---: |
| Group A | 4 |
| Group B | 7 |
| Group C | 2 |
| Group D | 5 |

Data origin: invented for illustration v0.1 in this repository. There is no external dataset, measurement, inference, verified mathematical claim, or independent review. This chart is a static drawing, not a data visualization implementation.

## Source attribution and evidence boundary

- **Reading reference:** [REF-003 in the inventory](REFERENCES.md#ref-003--static-descriptive-statistics) — Barbara Illowsky and Susan Dean, *Introductory Statistics 2e*, OpenStax, 2023, 2nd edition, chapter 2 introduction ([publisher page](https://openstax.org/books/introductory-statistics-2e/pages/2-introduction)). The bibliographic access date recorded by issue #3 is 2026-12-31. This is background reading, **not the data origin**; no source figure, exercise or text is reproduced.
- **Accessibility reference:** [REF-006 in the inventory](REFERENCES.md#ref-006--web-accessibility) — W3C, *WCAG 2.2*, 12 December 2024 Recommendation ([dated version](https://www.w3.org/TR/2024/REC-WCAG22-20241212/)). Text alternatives, keyboard access, color-independent meaning and readable contrast informed the visual plan. This is not a compliance audit or claim of conformance.
- **Evidence status:** Unresolved. The graphic is a concept illustration only. Independent review is pending; source identity and revision are separate from any future claim and its verification. Changes to data, assumptions, citation or artifact revision require a fresh check before a status can be changed.
- Original vector shapes and text only; no imported artwork, fonts, datasets or third-party assets. System font fallbacks may change the rendering slightly. No license grant is made.

## Verification and limitations

Render each SVG at its native viewBox size and inspect the full page, including all labels, bar lengths, table rows, source and status panel, focus depiction, margins and footer. The committed diagrams were visually inspected at 1440 × 960 and 390 × 1760. They contain SVG titles/descriptions and the separate Markdown text/table above, but image embedding and text alternative announcement can vary by reader.

The deterministic repository check checks both assets' static XML structure, required labels, chart/table/description consistency, bibliography references and documentation links; it does not render images, exercise real keyboard navigation, measure contrast, test assistive technology, or establish WCAG conformance. These are concept-only representations. No runtime, package, simulator, external assets, data processing, or domain-specific feature is delivered. No independent user testing or academic review has been performed.
