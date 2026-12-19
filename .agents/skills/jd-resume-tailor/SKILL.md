---
name: jd-resume-tailor
description: >-
  Orchestrates the 3-agent resume workflow (Candidate -> HR -> Hiring Manager)
  to generate either a rich generic cold/referral Staff Engineer resume or a
  JD-tailored resume passing ATS (>= 95%), HR Screening (>= 60%), and Hiring
  Manager Technical Competency (>= 70%).
---

# 3-Agent Resume Regeneration & JD Tailoring Workflow

Use this workflow whenever asked to tailor a resume for a Job Description or refresh the generic cold/referral Staff Engineer resume.

## Inputs
- **Mode A — Generic Cold & Referral Resume:** Updates `sections/*.tex` + `resume.tex` -> `resume.pdf` for broad Staff/Lead backend & distributed-systems outreach.
- **Mode B — JD-Tailored Resume:** Reads the target JD (file or pasted text), creates a self-contained variant under `variants/<company>-<role>/` (copying `resume.tex` and `sections/` so the generic master stays clean), and compiles `variants/<company>-<role>/resume.pdf`.

## Execution Loop (Max 3 Refinement Iterations)

### Step 1: Candidate Draft (`staff-candidate`)
1. Read `profile/career-master.md` (and the target JD if Mode B).
2. Apply `faang-staff-resume-writing` and `anti-ai-slop-humanizer` to draft/update the modular `.tex` sections using only verified facts.
3. Run `python3 .agents/skills/anti-ai-slop-humanizer/scripts/slop_audit.py <sections_dir>` and resolve every finding until **AI-feel <= 15%** and **`0` HIGH findings** (zero `-ing` chains, stiff AI verbs, slash/hyphen stacks, or non-metric tech bolds).
4. Compile twice with `pdflatex -interaction=nonstopmode -halt-on-error resume.tex`, check 0 warnings/overfull boxes, and inspect rendered PNG pages.

### Step 2: HR Screening (`hr-screener`)
1. Run `python3 .agents/skills/ats-resume-screener/scripts/ats_audit.py <pdf_path> [--jd <jd_file>]` and verify **ATS Score >= 95%**.
2. Run `python3 .agents/skills/resume-formatting-sanity-check/scripts/sanity_audit.py <pdf_path>` and verify **Formatting & Readability Sanity >= 90%** (`0` critical blockers).
3. Evaluate against multi-company career-site Staff Engineer benchmarks (or the target JD) using `hr-career-site-benchmark`, verifying **HR Screening Score >= 60%**.

### Step 3: Hiring Manager Assessment (`hiring-manager`)
1. Verify formatting/readability sanity (`sanity_audit.py`) and AI-slop cleanliness (`slop_audit.py`).
2. Evaluate technical depth, distributed systems rigor, Staff+ org leverage, and anti-slop authenticity using `hm-technical-competency-review`.
3. Verify **Technical Competency Score >= 70%**.

### Step 4: Feedback & Gate Check
- If **AI-feel <= 15%** (`0` HIGH findings via `slop_audit.py`), **ATS >= 95%**, **Formatting Sanity >= 90%** (`0` critical blockers), **HR >= 60%**, and **HM >= 70%**: clean intermediate `.aux`/`.log`/`.out` files and finalize the PDF + scorecard summary.
- If ANY gate fails: pass the exact deductions and concrete line-level critique back to `staff-candidate`, revise `.tex` without inventing unverified facts, recompile, and re-score.
