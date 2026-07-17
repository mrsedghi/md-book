"""Generate GitBook-compatible SUMMARY.md from the declared book structure."""

from pathlib import Path

import re

from scaffold_stage1 import DOCS, ROOT, VOLUMES, front_matter, human_title


def chapter_status(path):
    match = re.search(r"(?m)^status:\s*(draft|complete)\s*$", path.read_text(encoding="utf-8"))
    return match.group(1) if match else "draft"


def refresh_indexes() -> None:
    for section, (title, files) in VOLUMES.items():
        rows = []
        statuses = []
        for name in files:
            status = chapter_status(DOCS / section / name)
            statuses.append(status)
            label = "کامل" if status == "complete" else "پیش‌نویس"
            rows.append(f"- [{human_title(name)}]({name}) — {label}")
        index_status = "complete" if statuses and all(s == "complete" for s in statuses) else "draft"
        body = f'''\n# {title}\n\nاین جلد بخشی از «راهنمای جامع مهندس میدانی سامانه‌های ITS» است. وضعیت فصل‌ها:\n\n{chr(10).join(rows)}\n\n> [!WARNING]\n> وجود لینک به معنی کامل‌بودن فصل نیست؛ وضعیت معتبر هر فصل در Front Matter و `PROGRESS.md` ثبت می‌شود.\n'''
        (DOCS / section / "index.md").write_text(
            front_matter(title, f"{section}-index", 0, section, index_status) + body,
            encoding="utf-8",
        )


def main() -> None:
    refresh_indexes()
    lines = ["# فهرست کتاب", "", "- [صفحه آغاز](docs/index.md)"]
    for section, (title, files) in VOLUMES.items():
        lines.append(f"- [{title}](docs/{section}/index.md)")
        lines.extend(f"  - [{human_title(name)}](docs/{section}/{name})" for name in files)
    lines.extend([
        "- [واژه‌نامه](glossary.md)",
        "- [منابع](references.md)",
        "- [مرور سریع مصاحبه](interview-quick-review.md)",
        "- [نمایه عیب‌یابی](troubleshooting-index.md)",
        "- [چک‌لیست‌های عملی](practical-checklists.md)",
        "",
    ])
    (ROOT / "SUMMARY.md").write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
