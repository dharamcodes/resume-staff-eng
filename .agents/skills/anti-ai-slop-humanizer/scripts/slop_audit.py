#!/usr/bin/env python3
"""Audit modular LaTeX resume sections for AI writing tells, participle tails, and duplication."""

import pathlib
import re
import sys

AI_BUZZWORDS = [
    r"\bdelve(?:d|s|ing)?\b",
    r"\btapestry\b",
    r"\brealm\b",
    r"\bbeacon\b",
    r"\bcornerstone\b",
    r"\btestament\b",
    r"\bunderscore(?:d|s|ing)?\b",
    r"\bfoster(?:ed|s|ing)?\b",
    r"\bgarner(?:ed|s|ing)?\b",
    r"\bnavigat(?:e|ed|es|ing)\b",
    r"\bleverag(?:e|ed|es|ing)\b",
    r"\bspearhead(?:ed|s|ing)?\b",
    r"\brobust\b",
    r"\bseamless(?:ly)?\b",
    r"\bcutting[- ]edge\b",
    r"\bpivotal\b",
    r"\bsynerg(?:y|ies|ized|izing)\b",
    r"\bholistic\b",
    r"\bgame[- ]changer\b",
    r"\bstate[- ]of[- ]the[- ]art\b",
    r"\bproven track record\b",
    r"\bresults[- ]driven\b",
    r"\bdetail[- ]oriented\b",
    r"\bdynamic professional\b",
    r"\bproactive(?:ly)?\b",
    r"\bstreamlin(?:e|ed|es|ing)\b",
    r"\bcatalyz(?:e|ed|es|ing)\b",
    r"\btransformative\b",
    r"\bempower(?:ed|s|ing)?\b",
    r"\bcomprising\b",
    r"\bauthoring effort\b",
    r"\bend[- ]to[- ]end\b",
    r"\baccelerating\b",
]

SLOP_PHRASES = [
    r"\bno major bugs\b",
    r"\bsaving developer hours\b",
    r"\busing design patterns\b",
    r"\bworks day to day\b",
    r"\bnot only\b.*\bbut also\b",
    r"\bnot just\b.*\bbut\b",
    r"\bfurthermore\b",
    r"\bmoreover\b",
    r"\badditionally\b",
    r"\bultimately\b",
    r"\bserves as a\b",
    r"\bboasts\b",
    r"\bearlier work spans\b",
]

TRIAD_RE = re.compile(r"\b[a-zA-Z-]{4,},\s+[a-zA-Z-]{4,},?\s+and\s+[a-zA-Z-]{4,}\b")
PARTICIPLE_TAIL_RE = re.compile(
    r",\s+(?:reducing|cutting|aligning|maintaining|combining|handling|speeding|backed by|secured with)\b",
    re.IGNORECASE,
)
EM_DASH_RE = re.compile(r"---|—")
LLM_COMPOUND_RE = re.compile(
    r"\b(?!event-driven\b)[A-Za-z0-9/]+-(?:tied|standardized|aligned|focused|enabled|backed|powered|secured|grade)\b",
    re.IGNORECASE,
)
WHILE_GERUND_RE = re.compile(r"\bwhile\s+[a-z]+ing\b", re.IGNORECASE)
DOUBLE_BY_RE = re.compile(r"\bby\s+[\d.~]+%?\s+[^.]{0,35}\bby\s+[a-z]+ing\b", re.IGNORECASE)
XYZ_TEMPLATE_RE = re.compile(
    r"^[A-Z][a-z]+(?:ed|t)?\s+[^.]{5,75}?\s+(?:by|through|via|using|after)\s+[a-z]+ing\b"
)


def strip_latex(text: str) -> str:
    text = re.sub(r"\\textbf\{([^}]*)\}", r"\1", text)
    text = re.sub(r"\\textit\{([^}]*)\}", r"\1", text)
    text = re.sub(r"\\href\{[^}]*\}\{([^}]*)\}", r"\1", text)
    text = re.sub(r"\\[a-zA-Z]+\*?(?:\[[^\]]*\])?(?:\{[^}]*\})?", " ", text)
    text = text.replace(r"\%", "%").replace(r"\&", "&")
    return re.sub(r"\s+", " ", text).strip()


def extract_bullets(tex_path: pathlib.Path) -> list[tuple[int, str]]:
    bullets = []
    for idx, line in enumerate(tex_path.read_text(encoding="utf-8").splitlines(), 1):
        s = line.strip()
        if s.startswith(r"\item "):
            bullets.append((idx, strip_latex(s[6:])))
    return bullets


def jaccard(a: str, b: str) -> float:
    wa = set(re.findall(r"[a-z0-9]{3,}", a.lower()))
    wb = set(re.findall(r"[a-z0-9]{3,}", b.lower()))
    if not wa or not wb:
        return 0.0
    return len(wa & wb) / len(wa | wb)


def main() -> int:
    target = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "sections")
    files = sorted(target.glob("*.tex")) if target.is_dir() else [target]
    if not files:
        print(f"No .tex files found at {target}", file=sys.stderr)
        return 2

    findings: list[str] = []
    all_bullets: list[tuple[str, int, str]] = []
    participle_hits = 0

    for f in files:
        raw_lines = f.read_text(encoding="utf-8").splitlines()
        prev_verb = ""
        for lineno, raw in enumerate(raw_lines, 1):
            clean = strip_latex(raw)
            if not clean:
                continue
            for pat in AI_BUZZWORDS:
                if re.search(pat, clean, re.IGNORECASE):
                    findings.append(f"[AI-BUZZWORD] {f.name}:{lineno}: matches /{pat}/ -> {clean}")
            for pat in SLOP_PHRASES:
                if re.search(pat, clean, re.IGNORECASE):
                    findings.append(f"[SLOP-PHRASE] {f.name}:{lineno}: matches /{pat}/ -> {clean}")
            if EM_DASH_RE.search(raw):
                findings.append(f"[EM-DASH] {f.name}:{lineno}: {raw.strip()}")
            if f.name != "skills.tex" and TRIAD_RE.search(clean):
                m = TRIAD_RE.search(clean)
                findings.append(f"[TRIAD-CHECK] {f.name}:{lineno}: '{m.group(0)}' -> {clean}")
            if f.name != "skills.tex" and LLM_COMPOUND_RE.search(clean):
                m = LLM_COMPOUND_RE.search(clean)
                findings.append(f"[LLM-COMPOUND] {f.name}:{lineno}: '{m.group(0)}' -> {clean}")
            if f.name != "skills.tex" and WHILE_GERUND_RE.search(clean):
                m = WHILE_GERUND_RE.search(clean)
                findings.append(f"[WHILE-GERUND] {f.name}:{lineno}: '{m.group(0)}' -> {clean}")
            if f.name != "skills.tex" and DOUBLE_BY_RE.search(clean):
                findings.append(f"[DOUBLE-BY] {f.name}:{lineno}: {clean}")

        if f.name not in ("skills.tex", "projects.tex"):
            for lineno, b in extract_bullets(f):
                all_bullets.append((f.name, lineno, b))
                if PARTICIPLE_TAIL_RE.search(b):
                    participle_hits += 1
                    findings.append(f"[PARTICIPLE-TAIL] {f.name}:{lineno}: {b}")
                first_word = b.split()[0].lower() if b.split() else ""
                if first_word and first_word == prev_verb:
                    findings.append(f"[CONSECUTIVE-VERB] {f.name}:{lineno}: repeats '{first_word}'")
                prev_verb = first_word

    for i in range(len(all_bullets)):
        f1, l1, b1 = all_bullets[i]
        for j in range(i + 1, len(all_bullets)):
            f2, l2, b2 = all_bullets[j]
            sim = jaccard(b1, b2)
            if sim >= 0.58:
                findings.append(
                    f"[DUPLICATE-BULLET sim={sim:.2f}] {f1}:{l1} vs {f2}:{l2}\n"
                    f"  A: {b1}\n  B: {b2}"
                )

    formula_hits = sum(1 for _, _, b in all_bullets if XYZ_TEMPLATE_RE.search(b))
    if all_bullets and (formula_hits / len(all_bullets)) > 0.45:
        findings.append(
            f"[FORMULA-MONOTONY] {formula_hits}/{len(all_bullets)} bullets use identical 'Verb ... by/through/using -ing' structure"
        )

    total_bullets = max(1, len(all_bullets))
    ai_signal_pct = round(min(100.0, (len(findings) / total_bullets) * 100.0), 1)
    print(f"=== Anti-AI-Slop & Duplication Audit (Estimated AI-Pattern Signal: {ai_signal_pct:.1f}%, target <= 15%) ===")
    if not findings:
        print("PASS: 0 AI tells, slop phrases, participle tails, consecutive verb repeats, or duplicate bullets detected.")
        return 0
    for item in findings:
        print(f"- {item}")
    print(f"TOTAL FINDINGS: {len(findings)}")
    return 1 if ai_signal_pct > 15.0 or any("[AI-" in x or "[SLOP-" in x or "[DUPLICATE-" in x for x in findings) else 0


if __name__ == "__main__":
    raise SystemExit(main())
