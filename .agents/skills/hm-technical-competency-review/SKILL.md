---
name: hm-technical-competency-review
description: >-
  Assesses the resume as an Engineering Hiring Manager against Staff and Technical
  Lead job expectations across technical depth, distributed systems rigor,
  operational excellence, and org leverage. Minimum pass score is >= 70%.
---

# Hiring Manager Technical Competency Review (Pass Threshold >= 70%)

Evaluates whether the candidate clears the technical bar for a **Staff Software Engineer / Technical Lead** interview loop.

## Review Procedure
1. Read `sections/*.tex` (and `extracted` text of `resume.pdf`).
2. Benchmark against similar Staff/Lead Engineer postings (using [hm-competency-rubric.md](./references/hm-competency-rubric.md) and live `search_web` checks when targeting a new company/JD).
3. Run `.agents/skills/anti-ai-slop-humanizer/scripts/slop_audit.py` and verify **AI-feel <= 15%** and **`0` HIGH findings** (no `-ing` participle chains, stiff AI verbs, compressed slash/hyphen stacks, non-metric bolding inside experience bullets, or robotic bullet monotony).
4. Score strictly across the 6 weighted dimensions below (`>= 70%` required to pass).

## Weighted Competency Rubric (100 Points — Pass >= 70%)
1. **Distributed Systems & Architecture Depth (25 pts):**
   - Evidence of HLD/LLD ownership, leader-worker async topologies, event sourcing, fault tolerance, reactive/non-blocking design, API governance.
2. **Scale, Latency & Reliability Engineering (20 pts):**
   - Concrete TPS/daily-volume scale, availability SLAs, p95/latency optimization mechanisms (Redis, SQL tuning, concurrency), and incident reduction via observability.
3. **Hands-On Implementation & Stack Rigor (15 pts):**
   - Credible modern Java (17+), Spring Boot, Python, Kafka, SQL/NoSQL, AWS/Kubernetes, OpenAPI/TDD, and verifiable open-source code (`smc4j`, `tragepro-api`).
4. **Cross-Team & Organizational Leverage (20 pts):**
   - Proof of influence beyond one squad: aligning API contracts across `3+ business units`, owning roadmaps across `4 client accounts`, driving multi-geo collaboration.
5. **Engineering Bar, Mentoring & Release Safety (10 pts):**
   - Mentoring engineers to full-time conversion, running architecture/code reviews, conducting system design interviews, staged rollouts/feature toggles without release freezes.
6. **Authenticity, Precision & Zero Slop (10 pts):**
   - Every claim reads like a real Staff engineer wrote it — crisp mechanism + metric, zero inflated AI adjectives, zero vague tails (`"no major bugs"`, `"saving developer hours"`), zero verbatim repetition.

## Required Output Format
- **Overall Technical Competency Score:** `XX%` (`PASS` if `>= 70%`, `FAIL` if `< 70%`)
- **Dimension Breakdown Table** with exact scores and evidence cited from the resume
- **Under-Leveled / Sloppy Bullets Flagged** (specific lines that read L5/Senior or vague)
- **Required Technical Fixes** for `staff-candidate` before final sign-off.
