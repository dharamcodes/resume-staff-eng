---
name: faang-staff-resume-writing
description: >-
  Writes FAANG L6/E6 Staff Software Engineer resumes in modular LaTeX using the
  Google XYZ impact formula, Staff-level scope framing, and strict non-redundancy.
  Use when authoring or revising generic cold/referral resumes or JD-tailored variants.
---

# FAANG Staff Engineer Resume Writing

Follow this playbook whenever writing or updating `sections/*.tex` or a JD-tailored variant in `variants/`.

## 1. Ground Truth First
1. Read [career-master.md](../../../profile/career-master.md) before writing a single line.
2. **Never fabricate** companies, job titles, dates, team sizes, financial figures, or tools not verified in `profile/career-master.md` or explicitly confirmed by the user.
3. Preserve exact section file boundaries (`header.tex`, `summary.tex`, `highlights.tex`, `skills.tex`, `experience.tex`, `projects.tex`, `education.tex`).

## 2. Staff-Level Positioning (L6/E6 Bar)
Apply the detailed frameworks in [staff-rubric-and-xyz.md](./references/staff-rubric-and-xyz.md):
- **Google XYZ Formula:** Every bullet must answer `[Outcome/Impact X] + [Measured Scale/Metric Y] + [Architecture/Technical Action Z]`.
- **Elevate from Senior to Staff using real scope:** Emphasize multi-unit API governance (`3+ business units`), multi-account roadmaps (`4 client accounts`), end-to-end HLD/LLD ownership (`8+ major features`), production reliability shifts (`80--100` to `10--15` issues/month), high-throughput distributed engines (`1,500+ TPS`, `1M+ Kafka messages/day`), mentoring (`4 engineers`), and interviewing.
- **Zero Verbatim Duplication Across Sections:**
  - `PROFESSIONAL SUMMARY`: High-altitude positioning (tenure, core stack, domain breadth, Staff leadership scope) in crisp implied first-person prose.
  - `CAREER HIGHLIGHTS`: Cross-role executive synthesis grouped by impact themes or distinct standout wins — never copy-paste sentences verbatim from `PROFESSIONAL EXPERIENCE`.
  - `PROFESSIONAL EXPERIENCE`: Concrete chronological evidence per role with architectural mechanisms and exact numbers.

## 3. Application Modes
- **Generic Cold & Referral Mode (Default Master):** Maximize breadth across distributed Java/Spring Boot/Kafka/AWS architecture, observability/reliability, cross-org roadmaps, and GenAI/RAG automation so both cold career-site screens and internal referrals immediately see L6/Staff fit.
- **JD-Tailored Mode:** Mirror exact terminology from the target JD where genuinely backed by `profile/career-master.md`, surface the most relevant projects/metrics in `PROFESSIONAL SUMMARY` and `CAREER HIGHLIGHTS`, and trim low-signal details if needed to stay cleanly within 2 pages.

## 4. LaTeX & Pagination Check
1. Keep single-column ATS macros (`\resumeExperience`, `\resumeEducation`, `resumeList`).
2. Escape LaTeX specials properly (`\%`, `\&`, `\textbar{}`, `\textasciitilde{}`, `--` for en-dash).
3. Compile twice with `pdflatex -interaction=nonstopmode -halt-on-error resume.tex`, confirm zero warnings/overfull boxes, and inspect rendered PNGs for a clean 2-page layout.
