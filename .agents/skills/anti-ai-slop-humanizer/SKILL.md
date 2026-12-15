---
name: anti-ai-slop-humanizer
description: >-
  Removes AI writing traces, generic resume slop, cliché verbs, forced triads, and
  verbatim cross-section duplication from engineering resumes. Use after drafting
  or revising any resume text and run scripts/slop_audit.py to verify cleanliness.
---

# Anti-AI-Slop Resume Humanizer

Adapted from Wikipedia's *Signs of AI Writing* and open-source `blader/humanizer` resume-mode guidelines.

## Multi-Pass Workflow

### Pass 1: Automated Slop & Duplication Scan
Run the deterministic audit script against `sections/`:
```bash
python3 .agents/skills/anti-ai-slop-humanizer/scripts/slop_audit.py sections/
```
Fix every flagged AI tell, filler phrase, em-dash abuse, uniform triad, or high-overlap duplicate bullet before passing to HR or Hiring Manager review.

### Pass 2: Lexical & Structural De-Slopping
Consult [ai-tells-dictionary.md](./references/ai-tells-dictionary.md) and enforce:
1. **Cut AI Vocabulary & Hype:** Never use *delve, tapestry, realm, leverage, spearheaded, orchestrated (as filler), robust, seamless, cutting-edge, pivotal, testament, foster, underscore, synergy, holistic, game-changer, ever-evolving, state-of-the-art, proven track record, results-driven, dynamic professional, proactive monitoring*.
2. **Kill Sloppy Resume Tails:** Replace vague non-metric fluff (`"with no major bugs"`, `"saving developer hours"`, `"using design patterns"`, `"resulting in improved performance"`) with the exact mechanism or verified metric.
3. **Break Rule-of-Three Triads:** Do not stack three adjectives or gerunds in every bullet (`"scalable, resilient, and fault-tolerant"`). Pick the single precise engineering property (`"fault-tolerant"`).
4. **No Negative Parallelisms:** Never write *"Not only X, but also Y"* or *"Not just a builder, but a..."*.
5. **Natural Rhythm & Burstiness:** Vary bullet length (mix punchy 1-line wins with 2-line architectural breakdowns). Avoid starting 3+ consecutive bullets with the same verb.
6. **Zero Verbatim Copy-Paste:** Summary, Highlights, and Experience must complement each other rather than repeating identical sentences.

### Pass 3: Re-Run Audit
Re-run `slop_audit.py` and confirm `0` high-severity tells and `0` verbatim bullet duplicates across sections.
