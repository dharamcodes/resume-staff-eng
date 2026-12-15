---
name: ats-resume-screener
description: >-
  Audits compiled resume PDF and LaTeX source for ATS parseability, linear text
  extraction, formatting compliance, and keyword density. Target ATS score >= 95%.
  Use when HR screens a generic or JD-tailored resume.
---

# ATS Resume Screener (Pass Threshold >= 95%)

Evaluates whether modern Applicant Tracking Systems (Greenhouse, Lever, Workday, iCIMS, Taleo, Ashby) parse the PDF cleanly without text loss, column scrambling, or missing core keywords.

## Mandatory Execution
Run the deterministic ATS audit script on the compiled `resume.pdf` (pass `--jd <path>` when screening against a specific job description):
```bash
python3 .agents/skills/ats-resume-screener/scripts/ats_audit.py resume.pdf
# or with a target JD:
python3 .agents/skills/ats-resume-screener/scripts/ats_audit.py resume.pdf --jd path/to/jd.txt
```

## Scoring Rubric (100 Points Total — Minimum Pass: 95%)
1. **PDF Text Extraction & Word Spacing Integrity (25 pts):**
   - Uses Ghostscript `txtwrite` to verify real inter-word spaces (no merged words like `Backendengineer`).
   - Verifies clean `fi`/`fl`/`ff` extraction without missing ligature glyphs, plus valid Unicode en-dashes and tildes.
2. **Single-Column Structural Compliance (20 pts):**
   - Zero layout `tabular`/`tabularx` tables, floating `tikz`/`textpos` boxes, or icon fonts (`fontawesome`) in `resume.tex` / `sections/*.tex`.
   - Page count within 1–2 pages (`2` pages optimal for 10-yr Staff Engineer).
3. **Standard Sections & Parseable Header Contact Info (20 pts):**
   - Recognizes standard uppercase headings: `PROFESSIONAL SUMMARY`, `CAREER HIGHLIGHTS` (or `SELECTED IMPACT`), `TECHNICAL SKILLS`, `PROFESSIONAL EXPERIENCE`, `OPEN-SOURCE PROJECTS` (or `PROJECTS`), `EDUCATION`.
   - Extracts full name, phone, email, location, LinkedIn URL, and GitHub URL cleanly.
4. **Chronological & Quantified Signal Integrity (15 pts):**
   - Every experience entry has explicit `Month YYYY – Month YYYY` or `Present` range.
   - High density of quantified metrics (`%`, `+`, `TPS`, `M+`, `K`, `ms`, `SLA`, availability).
5. **Staff Backend / JD Keyword Match (20 pts):**
   - Generic Staff Backend mode: verifies coverage of core distributed-systems Staff keywords (`Java`, `Spring Boot`, `Kafka`, `Microservices`, `Distributed Systems`, `System Design`, `AWS`, `Kubernetes`, `Docker`, `Redis`, `PostgreSQL`, `MongoDB`, `Prometheus`, `Grafana`, `CI/CD`, `REST`, `OpenAPI`, `Architecture`, `Mentoring`).
   - JD-tailored mode (`--jd`): extracts high-signal technical & leadership terms from the JD and reports matched vs. missing keywords.

## Action on Failure (< 95%)
Report the exact category deductions and return specific LaTeX or phrasing fixes to `staff-candidate`. Never round up a `< 95%` score.
