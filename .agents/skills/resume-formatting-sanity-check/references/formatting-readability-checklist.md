# Resume Formatting, ATS & Readability Checklist

Reference thresholds used by `scripts/sanity_audit.py` and verified by HR & Hiring Manager agents.

## 1. Critical vs. Warning Findings

### `[CRITICAL]` (Blocks Release Regardless of Score)
- Missing PDF accessibility primitives in `resume.tex` (`\pdfgentounicode=1`, `\pdfinterwordspaceon`, `glyphtounicode`, `cmap`, `\DisableLigatures[f]`).
- Multi-column or layout-table constructs (`tabular`, `tabularx`, `multicols`, `tikzpicture`, `fontawesome`).
- Divider rules (`\titlerule`) placed on `\subsection` or job entries instead of top-level `\section`.
- Inline LaTeX math-mode (`$...$`) inside `sections/*.tex` or literal `$` glyphs breaking PDF text tokens (`$A/B$`, `$2/3$`, `$CI/CD$`).
- Lookalike typos in LaTeX source or PDF Unicode stream (`GenAl`, `Generative Al`, `\bUl\b`, `RFCS`).
- Page count outside `1–2` pages (`0` or `>= 3` pages), clipped text (`bbox` outside safe printable margins), or orphaned heading alone at bottom of Page 1.
- Unmapped / PUA glyphs (`\ufffd`, `U+F000–U+F8FF`) or merged words (`>= 24` unbroken lowercase letters).

### `[WARN]` (Deducts Points; Fix If Score < 90% or Visually Disruptive)
- Trailing 1-word orphan line wraps (`<= 10` characters ending a bullet's last line) exceeding 1 occurrence.
- Overly long bullets (`> 34` words) or dense multi-context bullets mixing `>= 2` unrelated deliverables.
- `PROFESSIONAL SUMMARY` over `65` words (`> 4–5` lines) or final page under-filled (`< 40%` inked vertical span).
- Mixed education hyphen spacing (`2016 - 2017` alongside `2022--2024`).
- Non-chronological employer ordering or missing `profile/career-master.md` employer match.

## 2. Vision-OCR vs. Real PDF Text Layer Note
- Sans-serif fonts (`Carlito`) draw uppercase `I` as a straight vertical bar (`|`). External vision-based PDF-to-Markdown tools sometimes misread clean `GenAI`, `RFCs`, `A/B`, or `Class 2/3` as `GenAl`, `RFCS`, `$A/B$`, or `Class $2/3$`.
- Real ATS systems read the PDF `ToUnicode` CMap stream (`gs -sDEVICE=txtwrite`), NOT low-DPI screenshots. Always verify the actual PDF Unicode codepoints (`0x49` for `I`, `0x73` for `s`, zero `0x24` `$`) via `sanity_audit.py` before modifying clean LaTeX source.
