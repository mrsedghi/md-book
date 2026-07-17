"""Merge chapters in reading order into a Pandoc-friendly Markdown file."""

import re
from pathlib import Path

from scaffold_stage1 import DOCS, ROOT, VOLUMES


FRONT_MATTER = re.compile(r"\A---\s*\n.*?\n---\s*\n", re.DOTALL)
PAGE_BREAK = '\n\n<div style="page-break-after: always;"></div>\n\n'


def anchor_for(filename: str, section: str) -> str:
    if Path(filename).name == "index.md":
        return section
    return Path(filename).stem.split("-", 1)[-1]


def rewrite_local_links(text: str, section: str) -> str:
    """Make chapter links valid after source files move into one merged document."""
    pattern = re.compile(r"\[([^\]]+)\]\((?!https?://|mailto:)([^)#]+\.md)(?:#[^)]+)?\)")

    def replace(match: re.Match[str]) -> str:
        target = Path(match.group(2).replace("\\", "/"))
        target_section = target.parent.name if target.parent.name not in {"", ".", ".."} else section
        if target.name == "index.md" and target.parent.name == "..":
            target_section = section
        return f"[{match.group(1)}](#{anchor_for(target.name, target_section)})"

    return pattern.sub(replace, text)


def main() -> None:
    output = ROOT / "build" / "its-field-engineer-handbook-complete.md"
    output.parent.mkdir(exist_ok=True)
    parts = ["# راهنمای جامع مهندس میدانی سامانه‌های ITS\n"]
    for section, (title, files) in VOLUMES.items():
        parts.append(f'<a id="{section}"></a>\n\n## {title}')
        for name in files:
            text = (DOCS / section / name).read_text(encoding="utf-8")
            text = rewrite_local_links(FRONT_MATTER.sub("", text).strip(), section)
            parts.append(f'<a id="{anchor_for(name, section)}"></a>\n\n{text}')
    output.write_text(PAGE_BREAK.join(parts) + "\n", encoding="utf-8")
    print(output)


if __name__ == "__main__":
    main()
