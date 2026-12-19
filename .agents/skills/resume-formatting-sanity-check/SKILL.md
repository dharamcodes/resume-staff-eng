---
name: resume-formatting-sanity-check
description: >-
  Audits compiled resume PDF and modular LaTeX sources for formatting hygiene,
  ATS text-layer integrity, visual layout balance, readability, orphan wraps,
  lookalike glyph typos, and chronological/profile parity. Use in both
  hr-screener and hiring-manager reviews before sign-off.
---

# Resume Formatting, ATS & Readability Sanity Check (Pass Threshold >= 90%)

Shared quality-gate skill for **HR Screener** and **Hiring Manager** agents verifying that a compiled resume PDF (`resume.pdf` or `variants/<slug>/resume.pdf`) and its modular LaTeX sources (`resume.tex`, `sections/*.tex`) pass every structural, visual, glyph-layer, readability, and factual-parity check cleanly.

## Mandatory Execution

Run the deterministic formatting and readability audit script after `pdflatex` compilation:

```bash
python3 .agents/skills/resume-formatting-sanity-check/scripts/sanity_audit.py resume.pdf
# For a JD-tailored variant:
python3 .agents/skills/resume-formatting-sanity-check/scripts/sanity_audit.py variants/<slug>/resume.pdf
```

Pass criteria: **Score >= 90% (`90 / 100`)** and **`0` critical blockers** (`[CRITICAL]`).

## Five Audit Dimensions (100 Points Total)

Consult [formatting-readability-checklist.md](./references/formatting-readability-checklist.md) for detailed thresholds and remediation steps.

1. **LaTeX Source & ATS Structural Hygiene (25 pts):**
   - Required PDF accessibility & spacing directives in `resume.tex` (`glyphtounicode`, `\pdfgentounicode=1`, `\pdfinterwordspaceon`, `cmap`, `\DisableLigatures[f]`, `carlito` `sfdefault,lf`).
   - Strictly single-column layout: zero `tabular`/`tabularx`, `multicols`, `fontawesome`, `tikzpicture`, or floating frames.
   - Divider rule `\titlerule` used strictly in top-level `\titleformat{\section}`, never subsections.
   - Zero math-mode `$...$` in resume text (`sections/*.tex`), zero mid-sentence em-dashes (`---`/`—`), readable margins (`>= 0.35in`) and font size (`9.5pt–11pt`), valid `https://` / `mailto:` hyperlinks.

2. **PDF Text-Layer, Glyph & Lookalike Integrity (20 pts):**
   - Decompresses PDF content streams and inspects Ghostscript `txtwrite` Unicode output per page.
   - Confirms zero literal `$` tokens inside text operators, zero unmapped/PUA glyphs (`\uf000-\uf8ff`, `\ufffd`), zero merged words (`[a-z]{24,}`), and intact `fi`/`fl`/`ff` ligatures.
   - Verifies exact uppercase `I` (`U+0049`) on tokens vulnerable to sans-serif `l`/`I` confusion (`GenAI`, `Generative AI`, `UI`, `CI/CD`, `SLI`) and exact lowercase `s` (`U+0073`) on plural acronyms (`RFCs`, `APIs`, `SLAs`). *(Flags `GenAl`, `Ul`, `RFCS` source typos while distinguishing harmless external vision-OCR quirks.)*

3. **Visual Layout Balance, Page Budget & Orphan/Widow Guards (20 pts):**
   - Runs Ghostscript `bbox` per page to measure inked page geometry against A4/Letter dimensions.
   - Enforces `1–2` pages (`2` pages target for ~10 years experience), healthy margin clearance (`>= 20pt` inset), balanced fill (`Page 1 >= 70%`, `final page >= 40%`), zero orphaned section/company headers at page bottoms, and `\needspace` protection on role macros and `EARLY CAREER`.

4. **Readability, Line Wraps & Sentence Focus (20 pts):**
   - Flags multi-line walls (`> 3` wrapped lines or `> 34` words per bullet), long `PROFESSIONAL SUMMARY` paragraphs (`> 65` words), overloaded multi-clause bullets, and excessive 1-word trailing orphan line wraps across rendered PDF lines.
   - Checks `skills.tex` for empty buzzword filler (`Team Player`, `Hardworking`, `Problem Solving`, `Fast Learner`).

5. **Chronological Formatting & Career-Master Parity (15 pts):**
   - Enforces uniform `Month YYYY -- Month YYYY / Present` date formatting, reverse-chronological employer ordering across `experience.tex` and `early-career.tex`, and consistent `YYYY--YYYY` education year ranges without spaces.
   - Cross-checks every company heading in `experience.tex` / `early-career.tex` against `profile/career-master.md` to prevent unverified employer drift.

## Action on Failure or Critical Blockers

- Return exact failing check tags (`[CRITICAL]` or `[WARN]`), file/line numbers, and exact fixes to `staff-candidate`.
- Do not approve a build with `< 90%` sanity score or any `[CRITICAL]` formatting/ATS violation.
