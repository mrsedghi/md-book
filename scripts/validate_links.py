"""Validate local Markdown links, images and explicit heading anchors."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote

from scaffold_stage1 import ROOT


LINK = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


def anchor_set(path: Path) -> set[str]:
    anchors = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("#"):
            title = line.lstrip("#").strip().lower()
            slug = re.sub(r"[^\w\u0600-\u06ff -]", "", title).replace(" ", "-")
            anchors.add(slug)
    return anchors


def main() -> int:
    errors: list[str] = []
    files = [p for p in ROOT.rglob("*.md") if not ({"build", "site"} & set(p.relative_to(ROOT).parts))]
    for source in files:
        text = source.read_text(encoding="utf-8")
        for raw in LINK.findall(text):
            target = raw.strip().strip("<>")
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            file_part, _, anchor = target.partition("#")
            destination = (source.parent / unquote(file_part)).resolve() if file_part else source.resolve()
            if not destination.exists():
                errors.append(f"{source.relative_to(ROOT)}: missing {target}")
            elif anchor and destination.suffix.lower() == ".md" and anchor not in anchor_set(destination):
                errors.append(f"{source.relative_to(ROOT)}: invalid anchor {target}")
    if errors:
        print("\n".join(errors))
        return 1
    print(f"OK: checked {len(files)} Markdown files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
