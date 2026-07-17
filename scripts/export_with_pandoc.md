# خروجی با Pandoc

ابتدا `python scripts/merge_markdown.py` را اجرا کنید. سپس، با نصب Pandoc، خروجی‌های زیر قابل تولیدند.

```bash
pandoc build/its-field-engineer-handbook-complete.md --from=gfm --toc --number-sections --standalone --output=build/its-field-engineer-handbook.html
```

```bash
pandoc build/its-field-engineer-handbook-complete.md --from=gfm --toc --number-sections --output=build/its-field-engineer-handbook.docx
```

```bash
pandoc build/its-field-engineer-handbook-complete.md --from=gfm --toc --number-sections --output=build/its-field-engineer-handbook.epub
```

برای PDF فارسی معمولاً یک موتور LaTeX با پشتیبانی Unicode مانند XeLaTeX و فونت نصب‌شده لازم است:

```bash
pandoc build/its-field-engineer-handbook-complete.md --from=gfm --toc --number-sections --pdf-engine=xelatex -V mainfont="Tahoma" --output=build/its-field-engineer-handbook.pdf
```

نام فونت و بسته‌های LaTeX به سیستم‌عامل وابسته‌اند. پیش از انتشار، جهت متن، جدول‌ها، شکست صفحه و کدهای LTR را در خروجی نهایی بازبینی کنید.
