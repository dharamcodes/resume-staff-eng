---
name: anti-ai-slop-humanizer
description: >-
  Removes AI writing traces, generic resume slop, cliché verbs, '-ing' participle
  chains, compressed slash/hyphen stacks, non-metric bolding, forced triads, and
  duplication from engineering resumes. Run scripts/slop_audit.py after drafting
  or revising any resume text to verify <= 15% AI-feel and 0 HIGH findings.
---

# Anti-AI-Slop Resume Humanizer

Adapted from Wikipedia's *Signs of AI Writing* and open-source `blader/humanizer` resume-mode guidelines, paired with Staff-engineering 6-second scan hygiene.

## Multi-Pass Workflow

### Pass 1: Automated Deep AI-Smell & Duplication Scan
Run the deterministic audit script against `sections/` (or a Markdown `.md` draft):
```bash
python3 .agents/skills/anti-ai-slop-humanizer/scripts/slop_audit.py sections/
```
The audit checks **AI-feel <= 15%** and **`0` HIGH findings** across:
- Banned AI buzzwords (`AI-BUZZWORD`) and stiff AI resume verbs (`AI-STIFF-VERB`)
- Both comma'd and un-comma'd `-ing` participle chains (`PARTICIPLE-CHAIN`)
- Compressed slash and hyphen stacks (`SLASH-STACK`, `HYPHEN-STACK`)
- Non-metric or technology bolding inside experience bullets (`TECH-BOLD`)
- Bullet rhythm variance, consecutive/overused opening verbs, and 20–30% outcome-first lead ratio (`LOW-OUTCOME-LEAD`, `LOW-RHYTHM-VARIANCE`, `FORMULA-MONOTONY`, `ROLE-VERB-REPEAT`, `VERB-OVERUSE`)
- Summary brevity (`<= 55` words, `<= 3` sentences) and cross-section echoes (`SUMMARY-BLOAT`, `CROSS-SECTION-ECHO`, `DUPLICATE-BULLET`)
- Grammar/article/casing typos (`GRAMMAR-TYPO`)

### Pass 2: Lexical, Structural & 6-Second Scan Humanization
Consult [ai-tells-dictionary.md](./references/ai-tells-dictionary.md) and enforce:
1. **Kill `-ing` Participle Chains:** Never use `[Verb] + [System] + [-ing verb] + [Outcome]` (e.g., *"Created a pipeline cutting latency by 50%"*). Use plain connectors (`that`, `and`, `so`, `;`) instead (e.g., *"Built a pipeline that cut latency by 50%"*).
2. **Use Plain Engineering Verbs:** Replace stiff verbs (*Spearheaded, Leveraged, Constructed, Directed, Engineered, Collaborated, Partnered, Authored* for code, *Sustaining / to sustain, Orchestrated* as verb) with direct grounded verbs (*Built, Wrote, Cut, Ran, Shipped, Moved, Set up, Worked with, Handles, Owned, Designed, Governed*).
3. **Vary Bullet Rhythm & Outcome Leads:** Mix concise 1-line bullets with 2-line bullets, avoid starting consecutive bullets or >4 total bullets with the same verb, and lead with the outcome on **20–30%** of experience bullets (e.g., *"Cut monthly production issues from **80–100 down to 10–15**..."*).
4. **Remove Compressed Slash/Hyphen Stacks:** Write *"technical and system design interviews"* instead of *"technical/system design interviews"*, and *"a product induction site (~800K daily visitors)"* instead of *"an ~800K daily-visitor product induction site"*. Keep only standard atomic acronyms (`CI/CD`, `A/B`, `SLO/SLI` in Skills).
5. **Bold Only Quantitative Metrics & Outcomes:** Never bold technologies, frameworks, or tool names inside experience bullets; let `TECHNICAL SKILLS` carry stack scanning.
6. **Break Rule-of-Three Triads & Sloppy Tails:** Avoid 3-item rhetorical lists (`"scalable, resilient, and fault-tolerant"`), negative parallelisms (`"Not only X, but also Y"`), vague non-metric tails, and verbatim cross-section duplication.

### Pass 3: Re-Run Audit
Re-run `slop_audit.py` and confirm **AI-feel <= 15%** and **`0` HIGH findings** before passing to HR or Hiring Manager review.
