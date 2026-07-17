"""Validate chapter metadata, headings, status and minimum completeness signals."""

from __future__ import annotations

import re
import sys
from pathlib import Path

from scaffold_stage1 import DOCS, ROOT


REQUIRED_META = ("title", "slug", "chapter", "section", "description", "status")
VALID_NAME = re.compile(r"(?:index|\d{2}-[a-z0-9-]+)\.md$")


def validate(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    rel = path.relative_to(ROOT)
    errors: list[str] = []
    if not text.startswith("---\n") or "\n---\n" not in text[4:]:
        return [f"{rel}: missing front matter"]
    fm = text.split("---", 2)[1]
    for key in REQUIRED_META:
        if not re.search(rf"(?m)^{key}:\s*\S", fm):
            errors.append(f"{rel}: missing metadata {key}")
    status = re.search(r"(?m)^status:\s*(\w+)", fm)
    if not status or status.group(1) not in {"draft", "complete"}:
        errors.append(f"{rel}: invalid status")
    headings = [(len(m.group(1)), m.group(2)) for m in re.finditer(r"(?m)^(#{1,6})\s+(.+)$", text)]
    if sum(level == 1 for level, _ in headings) != 1:
        errors.append(f"{rel}: expected exactly one H1")
    previous = 0
    for level, title in headings:
        if previous and level > previous + 1:
            errors.append(f"{rel}: heading level jump before {title}")
        previous = level
    if not VALID_NAME.fullmatch(path.name):
        errors.append(f"{rel}: nonstandard filename")
    if status and status.group(1) == "complete" and path.name != "index.md":
        if len(text.split()) < 4000:
            errors.append(f"{rel}: complete chapter under 4000 words")
        if text.count("|---") < 3:
            errors.append(f"{rel}: complete chapter needs at least 3 tables")
        if "```mermaid" not in text:
            errors.append(f"{rel}: complete chapter missing Mermaid")
    if len(text.strip()) < 300:
        errors.append(f"{rel}: file too short")
    return errors


def main() -> int:
    errors = [e for path in DOCS.rglob("*.md") for e in validate(path)]
    report = ROOT / "build" / "validation-report.md"
    report.parent.mkdir(exist_ok=True)
    lines = ["# گزارش اعتبارسنجی", "", f"تعداد خطاها: {len(errors)}", ""]
    lines += ([f"- {e}" for e in errors] if errors else ["همهٔ کنترل‌های ساختاری با موفقیت گذشتند."])
    report.write_text("\n".join(lines) + "\n", encoding="utf-8")
    if errors:
        print("\n".join(errors))
        return 1
    print(f"OK: checked {len(list(DOCS.rglob('*.md')))} chapter files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
