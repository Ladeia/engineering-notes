"""Validate the documentation baseline (standard library only)."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "AGENTS.md",
    "CLAUDE.md",
    "CONTRIBUTING.md",
    ".github/pull_request_template.md",
    ".github/ISSUE_TEMPLATE/improvement.md",
    ".github/ISSUE_TEMPLATE/note.md",
    "ROADMAP.md",
    "templates/reading-note.md",
    "templates/technical-note.md",
    "README.md"
]


def main() -> int:
    errors = []
    for relative in REQUIRED:
        try:
            content = (ROOT / relative).read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            errors.append(f"{relative}: {exc}")
            continue
        if not content.strip() or not content.endswith("\n"):
            errors.append(f"{relative}: empty or missing final newline")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Documentation baseline: {len(REQUIRED)} required files validated.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
