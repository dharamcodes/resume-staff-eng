# AI Writing Tells & Resume Slop Dictionary

## 1. Banned AI Puffery & Filler Verbs
Replace inflated LLM house-style words with plain, verifiable engineering verbs:
- **Avoid:** `delve`, `tapestry`, `landscape`, `realm`, `beacon`, `cornerstone`, `testament`, `underscore`, `foster`, `garner`, `navigate`, `harness`, `leverage`, `spearhead`, `orchestrate` (when meaning simple coordination; use `orchestrator` only as a technical system noun), `champion`, `catalyze`, `revolutionize`, `elevate`, `streamline`.
- **Prefer:** `built`, `designed`, `architected`, `cut`, `reduced`, `raised`, `aligned`, `standardized`, `mentored`, `owned`, `migrated`, `replaced`, `automated`, `tuned`, `deployed`, `led`.

## 2. Banned Resume Cliché Adjectives & Phrases
- **Avoid:** `robust`, `seamless`, `seamlessly`, `cutting-edge`, `next-generation`, `state-of-the-art`, `best-in-class`, `world-class`, `mission-critical`, `end-to-end` (limit to max 1–2 genuine uses), `proven track record`, `results-driven`, `detail-oriented`, `fast-paced`, `dynamic`, `synergy`, `holistic`, `proactive`, `thought leadership`, `innovative solutions`, `impactful`.
- **Prefer:** Concrete technical traits (`event-driven`, `non-blocking`, `idempotent`, `fault-tolerant`, `multi-region`, `staged rollouts`, `zero-freeze`).

## 3. Structural AI Patterns
1. **Negative Parallelisms:** `"not just X, but Y"`, `"more than just X"`, `"beyond merely..."` -> Cut entirely.
2. **Forced Triads (Rule of Three):** `"fast, scalable, and secure"`, `"reliability, maintainability, and performance"` -> State the exact 1–2 verified attributes.
3. **Vague Trailing Gerunds:** `"...improving overall efficiency"`, `"...saving developer hours"`, `"...driving business value"`, `"...enhancing user experience"` -> State the actual measurable outcome or delete the clause.
4. **Awkward Third-Person Summary Diary:** `"Works day to day with..."` -> Write clean implied first-person resume prose (`"Collaborates across..."` or integrate into concrete scope).
5. **Em-Dash Overuse:** Reserve `--` (en-dash) strictly for numeric/date ranges (`2024 -- Present`, `80--100`). Do not scatter dramatic `--` or `---` mid-sentence in bullets.
6. **Weak/Informal Engineering Phrasing:** `"no major bugs"` -> `"zero Sev-1/production launch incidents"` (only if true) or `"clean production launch"` / `"without release regressions"`; `"using design patterns"` -> name the concrete pattern or architectural refactor (`"modular domain boundaries"`, `"standardized REST interfaces"`).
7. **Synthetic LLM Summary/Highlight Symmetry:**
   - Avoid smooth third-person marketing openers like `"Specializes in X across A, B, and C, combining Y with Z"`. Write direct, grounded career statements (`"Backend engineer with nearly 10 years... Across Luxoft and Ness..."`).
   - Avoid putting uniform bold category tags (`"**Distributed Systems & Scale:** ..."`, `"**Reliability & Observability:** ..."`) on every Career Highlight bullet; let plain, varied engineering sentences carry the highlights.
   - Prefer plain active verbs (`built`, `ran`, `set up`, `worked with`, `held`, `speeding up`) over elevated filler verbs (`engineered`, `deployed`, `implemented`, `delivered`, `accelerating`, `end-to-end`).
