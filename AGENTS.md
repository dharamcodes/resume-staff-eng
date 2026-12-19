# Resume Engineering Workspace Rules

This repository builds ATS-friendly, FAANG-grade Staff Engineer resumes in modular LaTeX using a three-agent quality pipeline.

## Workspace Layout
- `resume.tex` — Root LaTeX template combining modular section files (`sections/*.tex`).
- `sections/` — Modular section files (`header.tex`, `summary.tex`, `skills.tex`, `experience.tex`, `early-career.tex`, `projects.tex`, `education.tex`; optional `highlights.tex`).
- `profile/career-master.md` — Canonical source-of-truth fact inventory for Dharmendra Awasthi.
- `variants/` — Target directory for JD-tailored resume builds (`variants/<company>-<role>/`) so the generic cold/referral master in `sections/` stays intact.
- `.agents/agents/` — Three specialized agents:
  1. `staff-candidate` — Writes/revises FAANG-grade Staff Engineer resumes with minimal AI traces.
  2. `hr-screener` — Screens ATS compliance (`>= 95%`) and career-site Staff Engineer job fit (`>= 60%`).
  3. `hiring-manager` — Evaluates Staff/Lead technical competency (`>= 70%`).
- `.agents/skills/` — Modular skills and audit scripts powering the three agents.

## Non-Negotiable Rules
1. **Zero Fabrication:** Every employer, title, date, system, technology, and number must trace directly to `profile/career-master.md` or explicit user confirmation.
2. **Human Writing Only:** Follow `.agents/skills/anti-ai-slop-humanizer/SKILL.md` — strip AI buzzwords, forced triplets, generic slop, and duplicated phrasing across sections.
3. **ATS-Safe LaTeX:**
   - Single-column layout only; no `tabular`/`tabularx` layout grids, text boxes, or icon fonts.
   - Keep `glyphtounicode`, `cmap`, `\pdfinterwordspaceon`, `\DisableLigatures[f]`, and `carlito` (`sfdefault,lf`).
   - Divider lines (`\titlerule`) apply strictly to top-level `\section` headings, never subsections.
   - Compile with `pdflatex` twice, verify 0 warnings/overfull boxes, and keep clean 2-page pagination.
4. **Release Gates for Every Resume Build:**
   - **ATS Score:** `>= 95%` (verified via `.agents/skills/ats-resume-screener/scripts/ats_audit.py`)
   - **Formatting & Readability Sanity:** `>= 90%` and `0` critical blockers (verified via `.agents/skills/resume-formatting-sanity-check/scripts/sanity_audit.py`)
   - **HR Screening Score:** `>= 60%` against multi-company Staff Engineer career-site postings (or target JD)
   - **Hiring Manager Technical Score:** `>= 70%` against Staff/Lead Engineer technical competencies
