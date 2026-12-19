# AI Writing Tells & Resume Slop Dictionary

## 1. Banned AI Puffery & Stiff Resume Verbs
Replace inflated LLM house-style words and stiff resume verbs with plain, verifiable engineering verbs:
- **Never use (AI buzzwords):** `delve`, `tapestry`, `landscape`, `realm`, `beacon`, `cornerstone`, `testament`, `underscore`, `foster`, `garner`, `navigate`, `harness`, `robust`, `seamless`, `seamlessly`, `cutting-edge`, `next-generation`, `state-of-the-art`, `best-in-class`, `world-class`, `mission-critical`, `end-to-end` (avoid as filler), `proven track record`, `results-driven`, `detail-oriented`, `fast-paced`, `dynamic`, `synergy`, `holistic`, `proactive`, `thought leadership`, `innovative solutions`, `impactful`, `streamline`, `catalyze`, `revolutionize`, `empower`, `utilize`, `orchestrate` (as verb; `orchestrator`/`orchestration` is fine as a system noun).
- **Never use (stiff AI resume verbs):** `spearheaded`, `leveraged`, `constructed`, `directed`, `engineered`, `collaborated`, `partnered`, `authored` (for code/APIs), `sustaining` / `to sustain`.
- **Prefer plain engineering verbs:** `built`, `wrote`, `cut`, `reduced`, `ran`, `shipped`, `moved`, `set up`, `worked with`, `handles`, `owned`, `designed`, `governed`, `aligned`, `standardized`, `mentored`, `refactored`, `tuned`, `deployed`, `led`, `enforced`, `raised`, `sped up`.

## 2. Structural AI Smells to Eliminate
1. **`-ing` Participle Chains (Comma'd & Un-comma'd):**
   - Bad: `"Designed a Kafka pipeline processing 1M+ messages daily."` / `"Created an aggregator, cutting writing by 60%."`
   - Good: `"Designed a Kafka pipeline that processes 1M+ messages daily."` / `"Cut manual writing by 60% with a GenAI catalog aggregator."`
2. **Compressed Slash & Hyphen Stacks:**
   - Bad: `"technical/system design interviews"`, `"Java/Spring Boot"`, `"OAuth2/mTLS"`, `"an ~800K daily-visitor site"`.
   - Good: `"technical and system design interviews"`, `"Java and Spring Boot"`, `"OAuth2 and mTLS"`, `"a product induction site (~800K daily visitors)"`.
   - Exception: Standard atomic tokens `CI/CD`, `A/B`, `messages/day`, and `SLO/SLI` inside `TECHNICAL SKILLS`.
3. **Monotonous Bullet Rhythm & Verb Repetition:**
   - Lead with the outcome on **20–30%** of experience bullets (`"Cut monthly production issues from **80–100 down to 10–15**..."`).
   - Mix concise 1-line wins with 2-line architectural bullets.
   - Never start consecutive bullets—or `>= 2` bullets inside one role, or `> 4` bullets overall—with the same verb.
4. **Non-Metric Bolding Inside Experience:**
   - Bold **only** quantitative metrics and concrete outcomes (`**1,500+ TPS**`, `**99.9% availability**`, `**60%**`, `**10M+ subscribers**`, `**zero rollbacks**`). Never bold tools or frameworks inside experience bullets.
5. **Negative Parallelisms & Forced Triads:**
   - Cut `"not just X, but Y"` and 3-adjective/3-noun rhetorical stacking; state exact verified properties.
6. **Vague Trailing Gerunds & Sloppy Tails:**
   - Delete `"...improving overall efficiency"`, `"...saving developer hours"`, `"with no major bugs"`, `"using design patterns"`; name the exact architectural mechanism or verified metric.
7. **Em-Dash Overuse & Synthetic Symmetry:**
   - Reserve `--` strictly for numeric/date ranges (`2024 -- Present`, `80--100`). Do not scatter `---` or `—` mid-sentence.
   - Keep `PROFESSIONAL SUMMARY` to `2–3` lines (`<= 55` words) anchoring seniority, core stack, and top scale/leadership metrics without echoing experience bullets verbatim.
