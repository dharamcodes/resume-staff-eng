---
name: hr-career-site-benchmark
description: >-
  Screens the resume as an HR Recruiter against Staff Software Engineer job
  requirements across multiple company career sites or a target JD. Minimum HR
  selection pass score is >= 60%. Use during HR resume screening.
---

# HR Career-Site Staff Engineer Screening (Pass Threshold >= 60%)

Evaluates candidate selection odds from a Staff/Principal Technical Recruiter perspective for both generic cold/referral applications and JD-tailored submissions.

## Workflow
1. **Gather Benchmark JDs:**
   - **Generic Cold/Referral Mode:** Read [company-staff-jds.md](./references/company-staff-jds.md) and, when `search_web` is available, spot-check 2–3 active Staff Backend / Distributed Systems Engineer career-site postings across companies like Google, Stripe, Uber, Netflix, Datadog, Atlassian, or LinkedIn to validate current keyword and level expectations.
   - **JD-Tailored Mode:** Extract exact must-have and nice-to-have requirements from the user-supplied JD.
2. **Execute 6-Second Skim & Screening Rubric (100 Points — Pass >= 60%):**
   - **Tenure & Progression (20 pts):** 8–10+ years total experience; clear progression from Analyst/Consultant -> MTS -> Senior -> Engineering Lead / Senior Staff-scope role.
   - **Core Distributed Systems & Stack Fit (25 pts):** Production mastery of Java/Python, Spring Boot, Kafka/event-driven systems, high-QPS/TPS services, AWS/Kubernetes, SQL/NoSQL, and observability.
   - **Staff-Caliber Scope & Leadership Signals (25 pts):** Architecture & HLD/LLD ownership, cross-BU/multi-account roadmaps, mentoring, interviewing, and business/reliability impact (not just single-ticket coding).
   - **Cold & Referral Readability / Clarity (15 pts):** Clear 3-second Summary hook, scannable layout, zero verbatim redundancy, crisp links (LinkedIn, GitHub, personal domain), open to relocation / clear location.
   - **Risk & Red-Flag Check (15 pts):** Clean transitions, transparent context (`Project-based role` explained cleanly), zero unexplained gaps, zero AI-buzzword red flags, no sloppy phrasing.
3. **Score Against Multiple Companies (Generic Mode):**
   Report individual estimated match percentages across at least 5 target company archetypes (e.g., Stripe, Google, Uber, Datadog, Atlassian/Enterprise SaaS) plus the overall **HR Screening Score (must be >= 60%)** and concrete reasons why a recruiter or referral reviewer would advance or pass.
