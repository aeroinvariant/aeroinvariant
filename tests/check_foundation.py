from datetime import date
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
required = {
    "README.md": ("Concept-stage", "CONTRIBUTING.md", "docs/SCOPE.md", "](docs/REFERENCES.md)",
                  "](docs/WORKSPACE_MOCKUPS.md)"),
    "docs/SCOPE.md": ("non-operational", "synthetic", "Excluded:"),
    "docs/STRUCTURE.md": ("not a functional application", "local-first"),
    "docs/REFERENCES.md": (
        "## Selection checklist", "## Exclusion checklist", "## Inventory",
        "## Claim and evidence record checklist",
        "## Accessibility and reproducibility rationale", "## Review boundary",
    ),
    "docs/WORKSPACE_MOCKUPS.md": (
        "## Desktop concept", "## Mobile concept",
        "## Information hierarchy and responsive layout plan",
        "## Keyboard navigation and focus order",
        "## Equivalent chart text and table", "## Source attribution and evidence boundary",
        "## Verification and limitations", "not a functional application",
        "not a compliance audit or claim of conformance",
        "mockups/workspace-desktop.svg", "mockups/workspace-mobile.svg",
        "REFERENCES.md#ref-003--static-descriptive-statistics",
        "REFERENCES.md#ref-006--web-accessibility",
    ),
    "docs/ROADMAP.md": ("M0", "M4", "Decision gate"),
    "CONTRIBUTING.md": ("passing CI", "pull request", "main"),
    ".github/pull_request_template.md": ("Closes #", "Checklist"),
}
errors = []
for filename, markers in required.items():
    path = root / filename
    if not path.is_file():
        errors.append(f"Missing {filename}")
        continue
    contents = path.read_text(encoding="utf-8")
    for marker in markers:
        if marker not in contents:
            errors.append(f"{filename}: missing {marker!r}")
# Validate the bibliography's explicit metadata, not the truth of external claims.
inventory = root / "docs/REFERENCES.md"
if inventory.is_file():
    text = inventory.read_text(encoding="utf-8")
    required_fields = {
        "Category", "Citation", "Version", "Source", "Locator", "Access date",
        "Access", "Summary", "Assumptions", "Limitations", "Verification",
    }
    required_categories = {
        "proofs and sets", "matrices", "descriptive statistics",
        "reproducibility", "citation metadata", "accessibility",
    }
    records = re.findall(
        r"^### (REF-\d{3}) — [^\n]+\n(.*?)(?=^#{2,3} |\Z)",
        text, flags=re.MULTILINE | re.DOTALL,
    )
    ids, urls, categories = set(), set(), set()
    for ref_id, body in records:
        if ref_id in ids:
            errors.append(f"Duplicate reference ID: {ref_id}")
        ids.add(ref_id)
        fields = {}
        for field, value in re.findall(r"^- \*\*([^:]+):\*\*([^\n]*)", body, re.MULTILINE):
            if field in fields:
                errors.append(f"{ref_id}: duplicate field {field}")
            fields[field] = value.strip()
        missing = required_fields - {key for key, value in fields.items() if value}
        if missing:
            errors.append(f"{ref_id}: missing or blank fields: {', '.join(sorted(missing))}")
        category = fields.get("Category")
        if category not in required_categories:
            errors.append(f"{ref_id}: unsupported category {category!r}")
        else:
            categories.add(category)
        source = fields.get("Source", "")
        if not re.fullmatch(r"<https://[^<>\s]+>", source):
            errors.append(f"{ref_id}: Source must be a single HTTPS link")
        else:
            url = source[1:-1]
            try:
                parsed = urlsplit(url)
                if not parsed.hostname or parsed.username or parsed.password:
                    raise ValueError("invalid source host")
            except ValueError:
                errors.append(f"{ref_id}: invalid Source URL")
            if url in urls:
                errors.append(f"{ref_id}: duplicate Source URL")
            urls.add(url)
        accessed = fields.get("Access date", "")
        try:
            if date.fromisoformat(accessed).isoformat() != accessed:
                raise ValueError("noncanonical date")
        except ValueError:
            errors.append(f"{ref_id}: Access date must be YYYY-MM-DD")
        if fields.get("Verification") not in {
            "Citation checked; no project claim or independent review established.",
            "Pending; no project claim or independent review established.",
        }:
            errors.append(f"{ref_id}: inventory must not assert project claim verification or independent review")
    if categories != required_categories:
        errors.append(f"Inventory missing categories: {', '.join(sorted(required_categories - categories))}")
    # Ensure malformed record headings cannot silently bypass the field checks.
    if len(records) != len(re.findall(r"^### REF-", text, re.MULTILINE)):
        errors.append("Malformed reference heading")
    for field in ("Claim ID and statement", "Source ID and locator", "Artifact version",
                  "Assumptions", "Verification method and evidence", "Status",
                  "Independent review", "Invalidation"):
        if f"| {field} |" not in text:
            errors.append(f"Claim record missing field: {field}")

# Check the two inert documentation illustrations and their shared text alternative.
# This is a structural check, not validation of an application or accessibility.
mockup_doc = root / "docs/WORKSPACE_MOCKUPS.md"
expected = {"A": "4", "B": "7", "C": "2", "D": "5"}
equivalent = "; ".join(f"Group {key}: {value}" for key, value in expected.items()) + "."
if mockup_doc.is_file():
    doc = mockup_doc.read_text(encoding="utf-8")
    table_rows = re.findall(r"^\| Group ([A-D]) \| (\d+) \|$", doc, re.MULTILINE)
    if table_rows != list(expected.items()) or equivalent not in doc:
        errors.append("Mockup documentation: equivalent chart text/table mismatch")

namespace = "{http://www.w3.org/2000/svg}"
allowed_attributes = {
    "svg": {"width", "height", "viewBox", "role", "aria-labelledby"},
    "title": {"id"}, "desc": {"id"},
    "rect": {"id", "x", "y", "width", "height", "rx", "fill", "stroke", "stroke-width"},
    "line": {"x1", "y1", "x2", "y2", "stroke", "stroke-width"},
    "circle": {"cx", "cy", "r", "fill", "stroke", "stroke-width"},
    "text": {"id", "x", "y", "fill", "font-family", "font-size", "font-weight",
             "text-anchor", "text-decoration"},
}
for filename, width, height, scale in (
    ("workspace-desktop.svg", 1440, 960, 46),
    ("workspace-mobile.svg", 390, 1760, 25),
):
    path = root / "docs/mockups" / filename
    if not path.is_file():
        errors.append(f"Missing mockup: {filename}")
        continue
    raw = path.read_text(encoding="utf-8")
    if re.search(r"<!|<\?|url\s*\(", raw, re.IGNORECASE):
        errors.append(f"{filename}: forbidden declaration or resource reference")
        continue
    try:
        svg = ET.fromstring(raw)
    except ET.ParseError as exc:
        errors.append(f"{filename}: invalid SVG XML: {exc}")
        continue
    if (svg.tag != namespace + "svg" or svg.get("role") != "img"
            or svg.get("aria-labelledby") != "mockup-title mockup-desc"
            or svg.get("width") != str(width) or svg.get("height") != str(height)
            or svg.get("viewBox") != f"0 0 {width} {height}"):
        errors.append(f"{filename}: missing image semantics or expected canvas")
    by_id = {}
    visible_text = []
    for element in svg.iter():
        tag = element.tag.removeprefix(namespace)
        if (element.tag != namespace + tag or tag not in allowed_attributes
                or set(element.attrib) - allowed_attributes[tag]):
            errors.append(f"{filename}: disallowed element or attribute: {tag}")
        if tag == "text":
            visible_text.append(element.text or "")
        eid = element.get("id")
        if eid:
            if eid in by_id:
                errors.append(f"{filename}: duplicate ID {eid}")
            by_id[eid] = element

    def label(eid, required_text, tag="text", exact=True):
        element = by_id.get(eid)
        actual = element.text or "" if element is not None else ""
        if (element is None or element.tag != namespace + tag
                or (actual != required_text if exact else required_text not in actual)):
            errors.append(f"{filename}: missing or incorrect {eid}")

    label("mockup-title", "static concept mockup", "title", False)
    label("mockup-desc", equivalent, "desc", False)
    label("concept-label", "Static concept · v0.1")
    label("skip-link", "Skip to reading area")
    label("library-title", "Library")
    label("selected-label", "Selected")
    label("reading-title", "Descriptive statistics")
    label("chart-title", "Invented group values")
    label("table-title", "Chart as text and table")
    label("evidence-title", "Reference & evidence")
    label("source-id", "REF-003")
    label("citation-title", "Introductory Statistics 2e")
    label("citation-version", "OpenStax · 2nd edition, 2023")
    label("source-boundary", "Reading reference, not data origin.")
    label("citation-link", "Read citation record")
    label("evidence-status", "Unresolved")
    label("evidence-limit", "No measurements or checked claim.")
    label("review-status", "Independent review: pending.")
    label("static-note", "no interactive controls", exact=False)
    for ref_id, topic in zip(
        range(1, 7), ("Proofs & sets", "Elementary matrices", "Descriptive statistics",
                      "Reproducibility", "Citation metadata", "Web accessibility")
    ):
        label(f"nav-REF-{ref_id:03d}", topic)
    if equivalent not in " ".join(visible_text):
        errors.append(f"{filename}: visible text alternative does not match")
    for key, value in expected.items():
        label(f"chart-label-{key}", f"Group {key}")
        label(f"chart-value-{key}", value)
        label(f"table-label-{key}", f"Group {key}")
        label(f"table-value-{key}", value)
        bar = by_id.get(f"chart-bar-{key}")
        # Width corresponds to the same literal value at that canvas's fixed scale.
        if (bar is None or bar.tag != namespace + "rect"
                or bar.get("width") != str(int(value) * scale)):
            errors.append(f"{filename}: chart bar {key} inconsistent with table value")

if errors:
    sys.exit("\n".join(errors))
print("Foundation, reference inventory, and static mockup document checks passed; no application functionality is tested.")
