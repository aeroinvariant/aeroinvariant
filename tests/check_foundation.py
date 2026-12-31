from datetime import date
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit

root = Path(__file__).resolve().parents[1]
required = {
    "README.md": ("Concept-stage", "CONTRIBUTING.md", "docs/SCOPE.md", "](docs/REFERENCES.md)"),
    "docs/SCOPE.md": ("non-operational", "synthetic", "Excluded:"),
    "docs/STRUCTURE.md": ("not a functional application", "local-first"),
    "docs/REFERENCES.md": (
        "## Selection checklist", "## Exclusion checklist", "## Inventory",
        "## Claim and evidence record checklist",
        "## Accessibility and reproducibility rationale", "## Review boundary",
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

if errors:
    sys.exit("\n".join(errors))
print("Foundation and reference inventory document checks passed; no application functionality is tested.")
