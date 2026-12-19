#!/usr/bin/env python3
"""Audit resume sources (.tex dir/file or .md) for deep AI smells, rhythm, and scan hygiene."""

from __future__ import annotations

from dataclasses import dataclass
import pathlib
import re
import statistics
import sys


@dataclass(frozen=True)
class Finding:
    severity: str  # HIGH | MEDIUM | LOW
    code: str
    location: str
    detail: str

    @property
    def weight(self) -> float:
        return {"HIGH": 4.5, "MEDIUM": 2.5, "LOW": 1.5}[self.severity]


AI_BUZZWORDS: list[tuple[str, str]] = [
    (r"\bdelve(?:d|s|ing)?\b", "delve"),
    (r"\btapestry\b", "tapestry"),
    (r"\brealm\b", "realm"),
    (r"\bbeacon\b", "beacon"),
    (r"\bcornerstone\b", "cornerstone"),
    (r"\btestament\b", "testament"),
    (r"\bunderscore(?:d|s|ing)?\b", "underscore"),
    (r"\bfoster(?:ed|s|ing)?\b", "foster"),
    (r"\bgarner(?:ed|s|ing)?\b", "garner"),
    (r"\bnavigat(?:e|ed|es|ing)\b", "navigate"),
    (r"\brobust\b", "robust"),
    (r"\bseamless(?:ly)?\b", "seamless"),
    (r"\bcutting[- ]edge\b", "cutting-edge"),
    (r"\bpivotal\b", "pivotal"),
    (r"\bsynerg(?:y|ies|ized|izing)\b", "synergy"),
    (r"\bholistic\b", "holistic"),
    (r"\bgame[- ]changer\b", "game-changer"),
    (r"\bstate[- ]of[- ]the[- ]art\b", "state-of-the-art"),
    (r"\bproven track record\b", "proven track record"),
    (r"\bresults[- ]driven\b", "results-driven"),
    (r"\bdetail[- ]oriented\b", "detail-oriented"),
    (r"\bdynamic professional\b", "dynamic professional"),
    (r"\bproactive(?:ly)?\b", "proactive"),
    (r"\bstreamlin(?:e|ed|es|ing)\b", "streamline"),
    (r"\bcatalyz(?:e|ed|es|ing)\b", "catalyze"),
    (r"\btransformative\b", "transformative"),
    (r"\bempower(?:ed|s|ing)?\b", "empower"),
    (r"\bcomprising\b", "comprising"),
    (r"\bauthoring effort\b", "authoring effort"),
    (r"\bend[- ]to[- ]end\b", "end-to-end"),
    (r"\baccelerating\b", "accelerating"),
    (r"\brevolutioniz(?:e|ed|es|ing)\b", "revolutionize"),
    (r"\bchampion(?:ed|s|ing)?\b", "champion"),
    (r"\belevat(?:e|ed|es|ing)\b", "elevate"),
    (r"\butiliz(?:e|ed|es|ing)\b", "utilize"),
    (r"\borchestrat(?:e|ed|es|ing)\b", "orchestrate (verb)"),
]

STIFF_AI_VERBS: list[tuple[str, str]] = [
    (r"\bspearhead(?:ed|s|ing)?\b", "spearheaded"),
    (r"\bleverag(?:e|ed|es|ing)\b", "leveraged"),
    (r"\bconstruct(?:ed|s|ing)?\b", "constructed"),
    (r"\bdirect(?:ed|s|ing)?\b", "directed"),
    (r"\bengineered\b", "engineered"),
    (r"\bcollaborat(?:e|ed|es|ing)\b", "collaborated"),
    (r"\bpartner(?:ed|s|ing)?\b", "partnered"),
    (r"\bauthored\b", "authored"),
    (r"\bsustain(?:ed|s|ing)?\b", "sustain/sustaining"),
    (r"\bto\s+sustain\b", "to sustain"),
]

SLOP_PHRASES: list[tuple[str, str]] = [
    (r"\bno major bugs\b", "no major bugs"),
    (r"\bsaving developer hours\b", "saving developer hours"),
    (r"\busing design patterns\b", "using design patterns"),
    (r"\bworks day to day\b", "works day to day"),
    (r"\bnot only\b.*\bbut also\b", "not only ... but also"),
    (r"\bnot just\b.*\bbut\b", "not just ... but"),
    (r"\bfurthermore\b", "furthermore"),
    (r"\bmoreover\b", "moreover"),
    (r"\badditionally\b", "additionally"),
    (r"\bultimately\b", "ultimately"),
    (r"\bserves as a\b", "serves as a"),
    (r"\bboasts\b", "boasts"),
    (r"\bearlier work spans\b", "earlier work spans"),
    (r"\bresulting in improved\b", "resulting in improved"),
]

TRIAD_RE = re.compile(r"\b[a-zA-Z-]{4,},\s+[a-zA-Z-]{4,},?\s+and\s+[a-zA-Z-]{4,}\b")
COMMA_PARTICIPLE_RE = re.compile(
    r",\s+(?!(?:including|excluding|during|morning|evening|ceiling|spring|string|thing|ring|king|wing|sing)\b)"
    r"([a-z]{3,}ing|backed by|secured with)\b"
)
PARTICIPLE_CHAIN_VERBS = {
    "achieving", "aggregating", "aligning", "automating", "boosting", "bridging",
    "combining", "connecting", "converting", "creating", "cutting", "decreasing",
    "delivering", "driving", "eliminating", "enabling", "enforcing", "ensuring",
    "exposing", "generating", "handling", "improving", "increasing", "lowering",
    "maintaining", "managing", "matching", "maximizing", "minimizing", "powering",
    "preventing", "processing", "producing", "providing", "raising", "reducing",
    "replacing", "routing", "scaling", "serving", "simplifying", "speeding",
    "supporting", "sustaining", "tracking", "transforming", "validating",
}
GERUND_PREPOSITIONS = {
    "after", "and", "before", "by", "for", "from", "in", "into", "of", "on",
    "or", "through", "to", "via", "while", "with", "without", "a", "an", "the",
    "its", "their", "our", "my", ",", ":", ";",
}
COMPOUND_NOUN_FOLLOWERS = {
    "platform", "platforms", "engine", "engines", "system", "systems",
    "service", "services", "pipeline", "pipelines", "library", "libraries",
    "microservices", "module", "modules", "layer",
}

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

ALLOWED_SLASH_TOKENS = {"ci/cd", "a/b", "messages/day", "msg/day"}
SLASH_STACK_RE = re.compile(r"(?<![/:])\b([A-Za-z0-9+.~]+/[A-Za-z0-9+.~]+(?:/[A-Za-z0-9+.~]+)*)\b")
DAILY_VISITOR_HYPHEN_RE = re.compile(r"\b(?:~?\d+[KkMm]?\+?\s+)?daily-[a-z]+\b|\b[a-z]+-[a-z]+-[a-z]+\b", re.IGNORECASE)
ALLOWED_TRIPLE_HYPHENS = {"end-to-end", "root-cause-analysis"}

OUTCOME_LEAD_RE = re.compile(
    r"^(?:Cut|Reduced|Raised|Increased|Sped\s+up|Improved|Lowered|Eliminated|Saved|Slashed|"
    r"Shipped\s+an?\s+MVP\s+in|Shipped\s+the\s+MVP\s+in|Delivered\s+.*\s+in\s+\d+|"
    r"Held\s+\d+%|Enforced\s+\d+%)\b"
)

TECH_BOLD_TOKENS = re.compile(
    r"\b(?:Java|Python|Spring|Boot|WebFlux|Modulith|Batch|Config|Resilience4j|Resilience4J|"
    r"Temporal|REST|gRPC|GraphQL|OpenAPI|ReactJS|Kafka|ZooKeeper|RabbitMQ|Redis|PostgreSQL|"
    r"MongoDB|SQL|AWS|EKS|ECS|Lambda|Gateway|SQS|SNS|MSK|RDS|DynamoDB|Docker|Kubernetes|"
    r"OpenShift|GenAI|RAG|LangChain|Chroma|Prometheus|Grafana|ELK|Jenkins|Gradle|"
    r"Testcontainers|WireMock|TDD|OAuth2|mTLS|Saga|CQRS)\b",
    re.IGNORECASE,
)
METRIC_HINT_RE = re.compile(r"\d|%|zero|millions|full-time|p99|sla", re.IGNORECASE)
GRAMMAR_PATTERNS: list[tuple[re.Pattern[str], str]] = [
    (re.compile(r"\ban\s+(?:~|\\textasciitilde\{\})?\d"), "wrong article 'an' before '~number'"),
    (re.compile(r"\bResilience4j\b"), "casing preference 'Resilience4j' (use 'Resilience4J')"),
    (re.compile(r"\bGenAl\b|\bUl\b|\bRFCS\b"), "OCR/lookalike typo"),
    (re.compile(r"\b([a-z]{2,})\s+\1\b", re.IGNORECASE), "repeated adjacent word"),
]


def normalize_tex_escapes(text: str) -> str:
    """Resolve parameterless LaTeX character macros before brace parsing."""
    return (
        text.replace(r"\textasciitilde{}", "~")
        .replace(r"\textbar{}", "|")
        .replace(r"\%", "%")
        .replace(r"\&", "&")
    )


def strip_markup(text: str) -> str:
    """Convert LaTeX or Markdown formatting into plain readable text."""
    text = normalize_tex_escapes(text)
    text = re.sub(r"\\textbf\{([^}]*)\}", r"\1", text)
    text = re.sub(r"\\textit\{([^}]*)\}", r"\1", text)
    text = re.sub(r"\\href\{[^}]*\}\{([^}]*)\}", r"\1", text)
    text = re.sub(r"\\[a-zA-Z]+\*?(?:\[[^\]]*\])?(?:\{[^}]*\})?", " ", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"\1", text)
    text = re.sub(r"`([^`]+)`", r"\1", text)
    return re.sub(r"\s+", " ", text).strip()


def extract_bold_spans(raw: str) -> list[str]:
    """Return bold spans from either LaTeX (\\textbf{...}) or Markdown (**...**)."""
    norm = normalize_tex_escapes(raw)
    spans = re.findall(r"\\textbf\{([^}]*)\}", norm)
    spans.extend(re.findall(r"\*\*([^*]+)\*\*", norm))
    return [strip_markup(s) for s in spans if s.strip()]


def detect_uncommad_participle_chains(clean: str) -> list[str]:
    """Detect '[Verb] ... [System] [-ing participle] [Object/Metric]' without false positives."""
    tokens = re.findall(r"[A-Za-z0-9~+./'-]+|[.,;:]", clean)
    hits: list[str] = []
    for idx, tok in enumerate(tokens):
        low = tok.lower()
        if low not in PARTICIPLE_CHAIN_VERBS:
            continue
        prev = tokens[idx - 1].lower() if idx > 0 else ""
        nxt = tokens[idx + 1].lower() if idx + 1 < len(tokens) else ""
        if idx == 0 or prev in GERUND_PREPOSITIONS or nxt in COMPOUND_NOUN_FOLLOWERS or nxt in {".", ",", ";", ""}:
            continue
        hits.append(f"{tokens[idx - 1]} {tok} {tokens[idx + 1]}")
    return hits


def jaccard(a: str, b: str) -> float:
    wa = set(re.findall(r"[a-z0-9]{3,}", a.lower()))
    wb = set(re.findall(r"[a-z0-9]{3,}", b.lower()))
    return (len(wa & wb) / len(wa | wb)) if wa and wb else 0.0


def check_line_smells(
    section_name: str,
    lineno: int,
    raw: str,
    clean: str,
    is_skills: bool,
    findings: list[Finding],
) -> None:
    loc = f"{section_name}:{lineno}"
    for pat, label in AI_BUZZWORDS:
        if re.search(pat, clean, re.IGNORECASE):
            findings.append(Finding("HIGH", "AI-BUZZWORD", loc, f"'{label}' -> {clean}"))
    for pat, label in STIFF_AI_VERBS:
        if re.search(pat, clean, re.IGNORECASE):
            findings.append(Finding("HIGH", "AI-STIFF-VERB", loc, f"stiff verb '{label}' -> {clean}"))
    for pat, label in SLOP_PHRASES:
        if re.search(pat, clean, re.IGNORECASE):
            findings.append(Finding("HIGH", "SLOP-PHRASE", loc, f"'{label}' -> {clean}"))
    for pat, label in GRAMMAR_PATTERNS:
        if pat.search(raw) or pat.search(clean):
            findings.append(Finding("LOW", "GRAMMAR-TYPO", loc, f"{label} -> {clean}"))
    if EM_DASH_RE.search(raw):
        findings.append(Finding("LOW", "EM-DASH", loc, raw.strip()))

    if is_skills:
        return

    if TRIAD_RE.search(clean):
        findings.append(Finding("MEDIUM", "TRIAD-CHECK", loc, f"'{TRIAD_RE.search(clean).group(0)}' -> {clean}"))
    if LLM_COMPOUND_RE.search(clean):
        findings.append(Finding("MEDIUM", "LLM-COMPOUND", loc, f"'{LLM_COMPOUND_RE.search(clean).group(0)}' -> {clean}"))
    if WHILE_GERUND_RE.search(clean):
        findings.append(Finding("MEDIUM", "WHILE-GERUND", loc, f"'{WHILE_GERUND_RE.search(clean).group(0)}' -> {clean}"))
    if DOUBLE_BY_RE.search(clean):
        findings.append(Finding("MEDIUM", "DOUBLE-BY", loc, clean))

    # Strip URLs before checking slash/hyphen stacks
    no_urls = re.sub(r"(?:https?://)?[a-z0-9.-]+\.[a-z]{2,}/\S+", " ", clean, flags=re.IGNORECASE)
    for m in SLASH_STACK_RE.finditer(no_urls):
        token = m.group(1)
        if token.lower() not in ALLOWED_SLASH_TOKENS and not re.fullmatch(r"\d+(?:\.\d+)*", token):
            findings.append(Finding("MEDIUM", "SLASH-STACK", loc, f"compressed '{token}' -> {clean}"))

    for m in DAILY_VISITOR_HYPHEN_RE.finditer(no_urls):
        phrase = m.group(0)
        if phrase.lower() not in ALLOWED_TRIPLE_HYPHENS:
            findings.append(Finding("MEDIUM", "HYPHEN-STACK", loc, f"compressed '{phrase}' -> {clean}"))


def audit_bullet(
    section_name: str,
    lineno: int,
    raw: str,
    clean: str,
    is_experience: bool,
    findings: list[Finding],
) -> None:
    loc = f"{section_name}:{lineno}"
    m_comma = COMMA_PARTICIPLE_RE.search(clean)
    if m_comma:
        findings.append(Finding("HIGH", "PARTICIPLE-CHAIN", loc, f"comma tail '{m_comma.group(0).strip()}' -> {clean}"))

    for hit in detect_uncommad_participle_chains(clean):
        findings.append(Finding("HIGH", "PARTICIPLE-CHAIN", loc, f"un-comma'd '-ing' chain '{hit}' -> {clean}"))

    if not is_experience:
        return

    for span in extract_bold_spans(raw):
        if TECH_BOLD_TOKENS.search(span) or not METRIC_HINT_RE.search(span):
            findings.append(
                Finding("MEDIUM", "TECH-BOLD", loc, f"non-metric/tech bold '{span}' in experience bullet -> {clean}")
            )

    wc = len(clean.split())
    if wc > 34:
        findings.append(Finding("MEDIUM", "BULLET-WALL", loc, f"{wc} words (> 34) -> {clean}"))


def parse_inputs(target: pathlib.Path) -> tuple[dict[str, list[tuple[int, str]]], list[tuple[str, int, str, str]], str]:
    """Return (file_raw_lines, bullets[(section, lineno, raw, clean)], summary_clean)."""
    file_lines: dict[str, list[tuple[int, str]]] = {}
    bullets: list[tuple[str, int, str, str]] = []
    summary_parts: list[str] = []

    if target.is_dir():
        files = sorted(target.glob("*.tex"))
        for f in files:
            lines = [(i, ln) for i, ln in enumerate(f.read_text(encoding="utf-8").splitlines(), 1)]
            file_lines[f.name] = lines
            for lineno, raw in lines:
                s = raw.strip()
                if f.name == "summary.tex" and s and not s.startswith(r"\section"):
                    summary_parts.append(strip_markup(s))
                if s.startswith(r"\item ") and f.name not in ("skills.tex",):
                    bullets.append((f.name, lineno, s[6:], strip_markup(s[6:])))
        return file_lines, bullets, " ".join(summary_parts).strip()

    raw_lines = [(i, ln) for i, ln in enumerate(target.read_text(encoding="utf-8").splitlines(), 1)]
    file_lines[target.name] = raw_lines
    current_sec = "BODY"
    for lineno, raw in raw_lines:
        s = raw.strip()
        if target.suffix == ".md":
            if s.startswith("## "):
                current_sec = s[3:].strip().upper()
                continue
            if current_sec == "PROFESSIONAL SUMMARY" and s and not s.startswith("---"):
                summary_parts.append(strip_markup(s))
            if s.startswith("- ") and current_sec not in ("TECHNICAL SKILLS", "EDUCATION"):
                sec_tag = f"{target.name}[{current_sec.lower()}]"
                bullets.append((sec_tag, lineno, s[2:], strip_markup(s[2:])))
        else:
            if s.startswith(r"\item "):
                bullets.append((target.name, lineno, s[6:], strip_markup(s[6:])))
    return file_lines, bullets, " ".join(summary_parts).strip()


def run_audit(target: pathlib.Path) -> tuple[list[Finding], float, dict[str, str]]:
    file_lines, all_bullets, summary_text = parse_inputs(target)
    findings: list[Finding] = []

    for fname, lines in file_lines.items():
        is_skills = fname == "skills.tex"
        for lineno, raw in lines:
            s = raw.strip()
            if not s or s.startswith("%") or s.startswith(r"\section"):
                continue
            if fname.endswith(".md") and re.match(r"^-\s+\*\*[A-Za-z &]+:\*\*", s):
                # Skip Markdown Technical Skills category lines
                continue
            clean = strip_markup(raw)
            if clean:
                check_line_smells(fname, lineno, raw, clean, is_skills, findings)

    exp_bullets: list[tuple[str, int, str, str]] = []
    role_verbs: dict[str, list[str]] = {}
    all_verbs: dict[str, int] = {}

    for sec, lineno, raw, clean in all_bullets:
        is_exp = (
            sec in ("experience.tex", "early-career.tex")
            or "[professional experience]" in sec
            or "[early career]" in sec
        )
        audit_bullet(sec, lineno, raw, clean, is_exp, findings)
        if sec not in ("projects.tex",) and "[open-source projects]" not in sec and "[projects]" not in sec:
            exp_bullets.append((sec, lineno, raw, clean))

    # Role-scoped consecutive & repeated verb checks
    cur_role = "default"
    prev_verb = ""
    for fname, lines in file_lines.items():
        if fname in ("skills.tex", "projects.tex", "summary.tex", "header.tex", "education.tex"):
            continue
        for lineno, raw in lines:
            s = raw.strip()
            if s.startswith(r"\resumeExperience") or s.startswith("### "):
                cur_role = f"{fname}:{lineno}"
                prev_verb = ""
                continue
            if s.startswith(r"\item ") or (fname.endswith(".md") and s.startswith("- ")):
                body = strip_markup(s[6:] if s.startswith(r"\item ") else s[2:])
                first = body.split()[0].lower() if body.split() else ""
                if not first:
                    continue
                if first == prev_verb:
                    findings.append(Finding("MEDIUM", "CONSECUTIVE-VERB", f"{fname}:{lineno}", f"repeats '{first}'"))
                prev_verb = first
                role_verbs.setdefault(cur_role, []).append(first)
                all_verbs[first] = all_verbs.get(first, 0) + 1

    for role_loc, verbs in role_verbs.items():
        dups = sorted({v for v in verbs if verbs.count(v) >= 2})
        if dups:
            findings.append(Finding("MEDIUM", "ROLE-VERB-REPEAT", role_loc, f"repeats verb(s) {dups} inside one role"))

    for verb, cnt in sorted(all_verbs.items()):
        if cnt > 4:
            findings.append(Finding("MEDIUM", "VERB-OVERUSE", "global", f"opening verb '{verb}' used {cnt} times (> 4)"))

    # Cross-bullet duplication & cross-section echo
    for i in range(len(exp_bullets)):
        s1, l1, _, b1 = exp_bullets[i]
        for j in range(i + 1, len(exp_bullets)):
            s2, l2, _, b2 = exp_bullets[j]
            sim = jaccard(b1, b2)
            if sim >= 0.55:
                findings.append(Finding("HIGH", "DUPLICATE-BULLET", f"{s1}:{l1} vs {s2}:{l2}", f"sim={sim:.2f}: '{b1}' vs '{b2}'"))

    if summary_text:
        sum_words = len(summary_text.split())
        sum_sents = len([p for p in re.split(r"[.!?]+", summary_text) if p.strip()])
        if sum_words > 55 or sum_sents > 3:
            findings.append(Finding("LOW", "SUMMARY-BLOAT", "summary", f"{sum_words} words, {sum_sents} sentences (target <= 55 words, <= 3 sentences)"))
        if not re.search(r"\d", summary_text):
            findings.append(Finding("MEDIUM", "SUMMARY-NO-METRICS", "summary", "summary lacks concrete scale metrics"))
        for sent in [p.strip() for p in re.split(r"[.!?]+", summary_text) if p.strip()]:
            for sec, lineno, _, b in exp_bullets:
                if jaccard(sent, b) >= 0.50:
                    findings.append(Finding("HIGH", "CROSS-SECTION-ECHO", f"summary vs {sec}:{lineno}", f"echoes '{b}'"))

    # Rhythm & outcome-lead balance across experience bullets
    n_exp = len(exp_bullets)
    outcome_leads = sum(1 for _, _, _, b in exp_bullets if OUTCOME_LEAD_RE.search(b))
    outcome_pct = (outcome_leads / n_exp * 100.0) if n_exp else 0.0
    if n_exp >= 6 and (outcome_pct < 18.0 or outcome_pct > 45.0):
        findings.append(
            Finding("MEDIUM", "LOW-OUTCOME-LEAD", "rhythm", f"{outcome_leads}/{n_exp} ({outcome_pct:.1f}%) bullets lead with outcome (target 20%–35%)")
        )

    formula_hits = sum(1 for _, _, _, b in exp_bullets if XYZ_TEMPLATE_RE.search(b))
    if n_exp and (formula_hits / n_exp) > 0.40:
        findings.append(
            Finding("MEDIUM", "FORMULA-MONOTONY", "rhythm", f"{formula_hits}/{n_exp} bullets follow identical 'Verb ... prep -ing' template")
        )

    wcs = [len(b.split()) for _, _, _, b in exp_bullets]
    wc_stdev = statistics.stdev(wcs) if len(wcs) > 1 else 0.0
    if len(wcs) >= 6 and wc_stdev < 2.2:
        findings.append(Finding("MEDIUM", "LOW-RHYTHM-VARIANCE", "rhythm", f"bullet word-count stdev={wc_stdev:.2f} (< 2.2); mix 1-line and 2-line bullets"))

    total_weight = sum(f.weight for f in findings)
    baseline = max(12.0, n_exp * 2.5)
    ai_feel_pct = round(min(100.0, (total_weight / baseline) * 100.0), 1)
    stats = {
        "bullets": str(n_exp),
        "outcome_lead": f"{outcome_leads}/{n_exp} ({outcome_pct:.1f}%)",
        "word_stdev": f"{wc_stdev:.2f}",
    }
    return findings, ai_feel_pct, stats


def main() -> int:
    target = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "sections")
    if not target.exists():
        print(f"Path not found: {target}", file=sys.stderr)
        return 2

    findings, ai_feel_pct, stats = run_audit(target)
    status = "PASS" if ai_feel_pct <= 15.0 and not any(f.severity == "HIGH" for f in findings) else "FAIL"
    print(
        f"=== Anti-AI-Slop & Deep AI-Feel Audit ({status}: {ai_feel_pct:.1f}% AI-feel, target <= 15%) ==="
    )
    print(
        f"Experience Bullets: {stats['bullets']} | Outcome-First: {stats['outcome_lead']} | Word-Count Stdev: {stats['word_stdev']}"
    )
    if not findings:
        print("PASS: 0 AI buzzwords, stiff verbs, '-ing' chains, slash/hyphen stacks, tech-bolds, duplicates, or rhythm smells.")
        return 0
    for f in findings:
        print(f"- [{f.severity}][{f.code}] {f.location}: {f.detail}")
    print(f"TOTAL FINDINGS: {len(findings)}")
    return 0 if status == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
