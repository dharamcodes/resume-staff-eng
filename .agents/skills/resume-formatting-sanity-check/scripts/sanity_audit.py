#!/usr/bin/env python3
"""Formatting, ATS text-layer, visual layout, readability, and consistency audit."""

from __future__ import annotations

import argparse
import datetime as dt
import pathlib
import re
import statistics
import subprocess
import sys
import tempfile
import zlib

FORBIDDEN_LATEX = [
    (r"\\begin\{tabular", "Layout table (tabular) scrambles ATS reading order"),
    (r"\\begin\{multicols", "Multi-column layout risks ATS column scrambling"),
    (r"\\usepackage.*fontawesome", "Icon fonts emit private-use Unicode glyphs"),
    (r"\\begin\{tikzpicture", "TikZ floating boxes are often skipped by ATS"),
]

REQUIRED_PREAMBLE = [
    (r"\\input\{glyphtounicode\}", "Missing \\input{glyphtounicode}"),
    (r"\\pdfgentounicode=1", "Missing \\pdfgentounicode=1"),
    (r"\\pdfinterwordspaceon", "Missing \\pdfinterwordspaceon"),
    (r"\\usepackage\{cmap\}", "Missing \\usepackage{cmap}"),
    (r"\\DisableLigatures\[f\]", "Missing \\DisableLigatures[f]"),
    (r"\\usepackage\[[^\]]*sfdefault[^\]]*\]\{carlito\}", "Missing carlito sfdefault font setup"),
]

LOOKALIKE_TYPOS = [
    (r"\bGenAl\b", "Literal lowercase 'l' typo in GenAI -> GenAl"),
    (r"\bGenerative\s+Al\b", "Literal lowercase 'l' typo in Generative AI -> Generative Al"),
    (r"\bUl\b", "Literal lowercase 'l' typo in UI -> Ul"),
    (r"\bCl/CD\b", "Literal lowercase 'l' typo in CI/CD -> Cl/CD"),
    (r"\bRFCS\b", "Uppercase S typo in RFCs -> RFCS"),
]

FILLER_SKILLS = [
    "team player",
    "hardworking",
    "problem solving",
    "fast learner",
    "quick learner",
    "self-starter",
    "detail oriented",
]

MONTH_MAP = {
    "Jan": 1, "Feb": 2, "Mar": 3, "Apr": 4, "May": 5, "Jun": 6,
    "Jul": 7, "Aug": 8, "Sep": 9, "Oct": 10, "Nov": 11, "Dec": 12,
}


def run_gs_text(pdf_path: pathlib.Path) -> list[str]:
    """Extract text split per rendered page using Ghostscript txtwrite."""
    pages: list[str] = []
    with tempfile.TemporaryDirectory() as tmp:
        pattern = str(pathlib.Path(tmp) / "page-%d.txt")
        res = subprocess.run(
            ["gs", "-q", "-dNOPAUSE", "-dBATCH", "-sDEVICE=txtwrite", f"-sOutputFile={pattern}", str(pdf_path)],
            capture_output=True,
            text=True,
            check=False,
        )
        if res.returncode != 0:
            raise RuntimeError(f"Ghostscript txtwrite failed: {res.stderr}")
        for p in sorted(pathlib.Path(tmp).glob("page-*.txt"), key=lambda x: int(re.search(r"\d+", x.stem).group(0))):
            pages.append(p.read_text(encoding="utf-8", errors="replace"))
    return pages


def run_gs_bbox(pdf_path: pathlib.Path) -> list[tuple[float, float, float, float]]:
    """Measure inked bounding box (llx, lly, urx, ury) per page via Ghostscript bbox."""
    res = subprocess.run(
        ["gs", "-q", "-dNOPAUSE", "-dBATCH", "-sDEVICE=bbox", str(pdf_path)],
        capture_output=True,
        text=True,
        check=False,
    )
    boxes: list[tuple[float, float, float, float]] = []
    for m in re.finditer(r"%%BoundingBox:\s+([\d.-]+)\s+([\d.-]+)\s+([\d.-]+)\s+([\d.-]+)", res.stderr):
        boxes.append(tuple(float(x) for x in m.groups()))  # type: ignore[arg-type]
    return boxes


def check_pdf_streams(pdf_path: pathlib.Path, page_texts: list[str]) -> tuple[bool, int]:
    """Verify page PDF text streams and extracted Unicode contain no stray '$' math tokens."""
    data = pdf_path.read_bytes()
    dollar_hits = 0
    for s in re.findall(rb"stream\r?\n(.*?)\r?\nendstream", data, re.S):
        try:
            dec = zlib.decompress(s).decode("latin1", "replace")
        except Exception:
            continue
        if "BT" not in dec or "FontForge" in dec or "eexec" in dec:
            continue
        for m in re.finditer(r"(\((?:[^)\\]|\\.)*\)\s*(?:Tj|')|\[[^\]]*\]\s*TJ)", dec):
            if "$" in m.group(1):
                dollar_hits += 1
    for ptxt in page_texts:
        dollar_hits += len(re.findall(r"\$[A-Za-z0-9/]+\$|\$[A-Za-z0-9/]+|[A-Za-z0-9/]+\$", ptxt))
    return dollar_hits == 0, dollar_hits


def strip_latex(text: str) -> str:
    text = re.sub(r"\\textbf\{([^}]*)\}", r"\1", text)
    text = re.sub(r"\\textit\{([^}]*)\}", r"\1", text)
    text = re.sub(r"\\href\{[^}]*\}\{([^}]*)\}", r"\1", text)
    text = text.replace(r"\textasciitilde{}", "~").replace(r"\textbar{}", "|")
    text = re.sub(r"\\[a-zA-Z]+\*?(?:\[[^\]]*\])?(?:\{[^}]*\})?", " ", text)
    text = text.replace(r"\%", "%").replace(r"\&", "&")
    return re.sub(r"\s+", " ", text).strip()


def parse_date_end(date_range: str) -> int:
    """Return comparable YYYYMM integer for reverse-chronological sorting check."""
    parts = re.split(r"\s*[-–]+\s*", date_range.strip())
    end = parts[-1].strip()
    if end.lower() == "present":
        now = dt.date.today()
        return now.year * 100 + now.month
    m = re.match(r"([A-Za-z]{3})\s+(\d{4})", end)
    if m and m.group(1) in MONTH_MAP:
        return int(m.group(2)) * 100 + MONTH_MAP[m.group(1)]
    return 0


def audit_latex_hygiene(tex_root: pathlib.Path, findings: list[tuple[str, float, str]]) -> None:
    resume_tex = (tex_root / "resume.tex").read_text(encoding="utf-8")
    sections = sorted((tex_root / "sections").glob("*.tex"))

    for pat, msg in REQUIRED_PREAMBLE:
        if not re.search(pat, resume_tex):
            findings.append(("CRITICAL", 4.0, f"resume.tex: {msg}"))

    for f in [tex_root / "resume.tex", *sections]:
        txt = f.read_text(encoding="utf-8")
        for pat, msg in FORBIDDEN_LATEX:
            if re.search(pat, txt):
                findings.append(("CRITICAL", 6.0, f"{f.name}: {msg}"))

    if re.search(r"\\titleformat\{\\subsection", resume_tex) or any(
        "\\titlerule" in f.read_text(encoding="utf-8") for f in sections
    ):
        findings.append(("CRITICAL", 4.0, "Divider rule (\\titlerule) must apply strictly to top-level \\section headings"))

    geom = re.search(r"\\usepackage\[([^\]]+)\]\{geometry\}", resume_tex)
    if geom:
        for side in ("top", "bottom", "left", "right"):
            m = re.search(rf"{side}=([\d.]+)in", geom.group(1))
            if m and float(m.group(1)) < 0.35:
                findings.append(("WARN", 2.0, f"Margin {side}={m.group(1)}in is narrower than 0.35in ATS/print safe minimum"))

    for f in sections:
        raw_txt = f.read_text(encoding="utf-8")
        for url in re.findall(r"\\href\{([^}]*)\}", raw_txt):
            if not url.startswith(("https://", "mailto:")):
                findings.append(("WARN", 1.5, f"{f.name}: Non-HTTPS or malformed hyperlink '{url}'"))
        for lineno, raw in enumerate(raw_txt.splitlines(), 1):
            if raw.lstrip().startswith("%"):
                continue
            if re.search(r"\$[^$]+\$", raw):
                findings.append(("CRITICAL", 5.0, f"{f.name}:{lineno}: LaTeX math-mode ($...$) found in text"))
            if re.search(r"---|—", raw):
                findings.append(("WARN", 1.5, f"{f.name}:{lineno}: Em-dash found; reserve '--' for ranges"))
            for pat, msg in LOOKALIKE_TYPOS:
                if re.search(pat, raw):
                    findings.append(("CRITICAL", 5.0, f"{f.name}:{lineno}: {msg}"))

    edu = tex_root / "sections" / "education.tex"
    if edu.exists():
        spaced = re.findall(r"\b\d{4}\s+-\s+\d{4}\b", edu.read_text(encoding="utf-8"))
        if spaced:
            findings.append(("WARN", 1.5, f"education.tex: Spaced hyphen in year range ({spaced[0]}); standardize to YYYY--YYYY"))


def audit_pdf_layer(pdf_path: pathlib.Path, page_texts: list[str], findings: list[tuple[str, float, str]]) -> None:
    full = "\n".join(page_texts)
    no_dollar, dollar_count = check_pdf_streams(pdf_path, page_texts)
    if not no_dollar:
        findings.append(("CRITICAL", 5.0, f"Raw PDF content stream contains {dollar_count} '$' token(s)"))

    if re.search(r"[\ufffd\uf000-\uf8ff]", full):
        findings.append(("CRITICAL", 6.0, "Unmapped or private-use Unicode glyph detected in extracted PDF text"))

    merged = re.findall(r"\b[a-z]{24,}\b", re.sub(r"\s+", " ", full).lower())
    if merged:
        findings.append(("CRITICAL", 5.0, f"Merged words detected (missing inter-word space): {merged[:3]}"))

    for pat, msg in LOOKALIKE_TYPOS:
        if re.search(pat, full):
            findings.append(("CRITICAL", 5.0, f"PDF text layer typo: {msg}"))

    if not re.search(r"features|verified|framework|workflow|algorithms|specifications", full.lower()):
        findings.append(("CRITICAL", 4.0, "Potential f-ligature loss in PDF text extraction"))


def audit_layout_and_bbox(tex_root: pathlib.Path, pdf_path: pathlib.Path, page_texts: list[str], findings: list[tuple[str, float, str]]) -> None:
    n_pages = len(page_texts)
    if n_pages < 1 or n_pages > 2:
        findings.append(("CRITICAL", 8.0, f"Page count is {n_pages}; target strict 1–2 pages"))

    boxes = run_gs_bbox(pdf_path)
    page_h = 842.0 if "a4paper" in (tex_root / "resume.tex").read_text(encoding="utf-8") else 792.0
    for idx, (llx, lly, urx, ury) in enumerate(boxes, 1):
        fill_pct = ((ury - lly) / (page_h - 50.0)) * 100.0
        if llx < 18 or lly < 18 or ury > (page_h - 14):
            findings.append(("CRITICAL", 4.0, f"Page {idx} bbox ({llx:.0f},{lly:.0f},{urx:.0f},{ury:.0f}) clips safe margin"))
        if idx == 1 and n_pages > 1 and fill_pct < 72.0:
            findings.append(("WARN", 3.0, f"Page 1 inked height is only {fill_pct:.0f}% (leaves noticeable bottom whitespace)"))
        if idx == n_pages and n_pages == 2 and fill_pct < 38.0:
            findings.append(("WARN", 2.5, f"Final page inked height is {fill_pct:.0f}% (< 38% sparse tail)"))

    if n_pages >= 2:
        p1_lines = [ln.strip() for ln in page_texts[0].splitlines() if ln.strip()]
        if p1_lines and p1_lines[-1].isupper() and len(p1_lines[-1]) <= 40:
            findings.append(("CRITICAL", 5.0, f"Orphaned section heading '{p1_lines[-1]}' stranded at bottom of Page 1"))

    if r"\needspace" not in (tex_root / "resume.tex").read_text(encoding="utf-8"):
        findings.append(("WARN", 2.0, "Missing \\needspace widow/orphan protection macro in resume.tex"))


def audit_readability(tex_root: pathlib.Path, page_texts: list[str], findings: list[tuple[str, float, str]]) -> dict[str, str]:
    summary_file = tex_root / "sections" / "summary.tex"
    sum_words = 0
    if summary_file.exists():
        body = " ".join(
            strip_latex(ln) for ln in summary_file.read_text(encoding="utf-8").splitlines()
            if not ln.strip().startswith(r"\section") and ln.strip()
        )
        sum_words = len(body.split())
        if sum_words > 65:
            findings.append(("WARN", 2.0, f"Summary is {sum_words} words (> 65-word 6-second skim target)"))

    bullet_wcs: list[int] = []
    for fname in ("experience.tex", "early-career.tex"):
        fpath = tex_root / "sections" / fname
        if not fpath.exists():
            continue
        for lineno, raw in enumerate(fpath.read_text(encoding="utf-8").splitlines(), 1):
            s = raw.strip()
            if s.startswith(r"\item "):
                clean = strip_latex(s[6:])
                wc = len(clean.split())
                bullet_wcs.append(wc)
                if wc > 34:
                    findings.append(("WARN", 2.0, f"{fname}:{lineno}: Dense {wc}-word bullet (> 34 words); tighten for readability"))

    orphan_wraps: list[str] = []
    for page_idx, ptxt in enumerate(page_texts, 1):
        lines = [ln.rstrip() for ln in ptxt.splitlines() if ln.strip()]
        for i in range(1, len(lines)):
            prev_ln, cur_ln = lines[i - 1], lines[i]
            if (prev_ln.lstrip().startswith("•") or re.match(r"^\s{2,}[A-Za-z0-9]", prev_ln)) and not cur_ln.lstrip().startswith("•"):
                if re.match(r"^\s+[a-z0-9-]+\.$", cur_ln) and len(cur_ln.strip()) <= 12:
                    orphan_wraps.append(f"p{page_idx}: '{cur_ln.strip()}'")
    if len(orphan_wraps) > 2:
        findings.append(("WARN", 2.0, f"{len(orphan_wraps)} single-word trailing orphan line wraps: {', '.join(orphan_wraps[:4])}"))

    skills_f = tex_root / "sections" / "skills.tex"
    if skills_f.exists():
        low_skills = skills_f.read_text(encoding="utf-8").lower()
        for filler in FILLER_SKILLS:
            if filler in low_skills:
                findings.append(("WARN", 2.0, f"skills.tex contains generic soft filler '{filler}'"))

    spread = f"min={min(bullet_wcs)}, max={max(bullet_wcs)}, stdev={statistics.stdev(bullet_wcs):.2f}" if len(bullet_wcs) > 1 else "n/a"
    return {"summary_words": str(sum_words), "bullet_spread": spread, "orphan_wraps": str(len(orphan_wraps))}


def audit_chronology_and_parity(tex_root: pathlib.Path, findings: list[tuple[str, float, str]]) -> int:
    roles: list[tuple[str, str, int]] = []
    for fname in ("experience.tex", "early-career.tex"):
        fpath = tex_root / "sections" / fname
        if not fpath.exists():
            continue
        for lineno, raw in enumerate(fpath.read_text(encoding="utf-8").splitlines(), 1):
            m = re.match(
                r"\\resumeExperience\{((?:[^{}]|\{\})+)\}\{((?:[^{}]|\{\})+)\}\{((?:[^{}]|\{\})+)\}",
                raw.strip(),
            )
            if m:
                title_company, dates, _ = m.groups()
                clean_tc = strip_latex(title_company)
                clean_dates = dates.replace("--", "-")
                if not re.match(r"^(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+\d{4}\s*--\s*(?:Present|(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+\d{4})$", dates.strip()):
                    findings.append(("WARN", 1.5, f"{fname}:{lineno}: Non-standard date range '{clean_dates}'"))
                roles.append((f"{fname}:{lineno}", clean_tc, parse_date_end(clean_dates)))

    for i in range(1, len(roles)):
        if roles[i][2] > roles[i - 1][2]:
            findings.append(("WARN", 2.5, f"Out-of-order chronology at {roles[i][0]} ({roles[i][1]})"))

    master = tex_root / "profile" / "career-master.md"
    if not master.exists() and tex_root.parent.name == "variants":
        master = tex_root.parent.parent / "profile" / "career-master.md"
    if master.exists():
        master_txt = master.read_text(encoding="utf-8")
        for loc, tc, _ in roles:
            company = tc.split("|")[-1].strip()
            if company not in master_txt:
                findings.append(("CRITICAL", 5.0, f"{loc}: Employer '{company}' missing from profile/career-master.md"))

    return len(roles)


def main() -> int:
    parser = argparse.ArgumentParser(description="Formatting, ATS & Readability Sanity Audit")
    parser.add_argument("pdf", type=pathlib.Path, help="Path to compiled resume PDF")
    args = parser.parse_args()

    pdf_path = args.pdf.resolve()
    if not pdf_path.exists():
        print(f"PDF not found: {pdf_path}", file=sys.stderr)
        return 2

    tex_root = pdf_path.parent
    findings: list[tuple[str, float, str]] = []
    page_texts = run_gs_text(pdf_path)

    audit_latex_hygiene(tex_root, findings)
    audit_pdf_layer(pdf_path, page_texts, findings)
    audit_layout_and_bbox(tex_root, pdf_path, page_texts, findings)
    stats = audit_readability(tex_root, page_texts, findings)
    role_count = audit_chronology_and_parity(tex_root, findings)

    deductions = sum(d for _, d, _ in findings)
    score = round(max(0.0, 100.0 - deductions), 1)
    criticals = [f for f in findings if f[0] == "CRITICAL"]
    status = "PASS" if score >= 90.0 and not criticals else "FAIL"

    print(f"=== Resume Formatting & Readability Sanity Audit ({status}: {score:.1f}% / 100%, threshold >= 90%) ===")
    print(
        f"Pages: {len(page_texts)} | Roles: {role_count} | Summary: {stats['summary_words']} words | "
        f"Bullets ({stats['bullet_spread']}) | Single-word orphan wraps: {stats['orphan_wraps']}"
    )
    if findings:
        print("Findings:")
        for sev, pts, msg in findings:
            print(f"  [{sev} -{pts:.1f}] {msg}")
    else:
        print("PASS: 0 LaTeX, glyph, visual-bbox, readability, or career-master parity issues detected.")

    return 0 if status == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
