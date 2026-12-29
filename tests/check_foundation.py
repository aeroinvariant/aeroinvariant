from pathlib import Path
import sys

root = Path(__file__).resolve().parents[1]
required = {
    "README.md": ("Concept-stage", "CONTRIBUTING.md", "docs/SCOPE.md"),
    "docs/SCOPE.md": ("non-operational", "synthetic", "Excluded:"),
    "docs/STRUCTURE.md": ("not a functional application", "local-first"),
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
if errors:
    sys.exit("\n".join(errors))
print("Foundation document checks passed; no application functionality is tested.")
