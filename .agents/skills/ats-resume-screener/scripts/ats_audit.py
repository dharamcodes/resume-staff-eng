#!/usr/bin/env python3
"""Deterministic ATS parser & scorer for compiled LaTeX resume PDFs (target >= 95%)."""

import argparse
import pathlib
import re
import subprocess
import tempfile

GENERIC_STAFF_KEYWORDS = [
    "java",
    "spring boot",
    "kafka",
    "distributed systems",
    "system design",
    "microservices",
    "event-driven",
    "aws",
    "kubernetes",
    "docker",
    "redis",
    "postgresql",
    "mongodb",
    "prometheus",
    "grafana",
    "ci/cd",
    "rest",
    "openapi",
    "architecture",
    "mentoring",
    "roadmap",
    "observability",
    "fault tolerance",
    "rag",
    "genai",
]

TECH_TOKEN_BANK = [
    "java", "python", "go", "golang", "rust", "c++", "typescript", "reactjs", "react",
    "spring boot", "spring cloud", "hibernate", "jpa", "kafka", "apache kafka", "rabbitmq",
    "sqs", "sns", "msk", "redis", "postgresql", "postgres", "mysql", "mongodb", "dynamodb",
    "aurora", "rds", "elasticache", "elasticsearch", "elk", "aws", "gcp", "azure", "eks",
    "ecs", "lambda", "fargate", "ec2", "s3", "cloudfront", "api gateway", "iam", "vpc",
    "kubernetes", "docker", "terraform", "ci/cd", "prometheus", "grafana", "datadog",
    "opentelemetry", "distributed systems", "system design", "hld", "lld", "microservices",
    "event-driven", "event sourcing", "reactive", "concurrency", "fault tolerance",
    "high availability", "scalability", "latency", "throughput", "rest", "openapi", "grpc",
    "graphql", "sql", "tdd", "agile", "scrum", "mentoring", "architecture", "roadmap",
    "stakeholder", "rag", "genai", "llm",
]


def extract_pdf_text(pdf_path: pathlib.Path) -> tuple[str, int]:
    with tempfile.TemporaryDirectory() as tmp:
        out_txt = pathlib.Path(tmp) / "out.txt"
        cmd = [
            "gs",
            "-dNOPAUSE",
            "-dBATCH",
            "-sDEVICE=txtwrite",
            f"-sOutputFile={out_txt}",
            str(pdf_path),
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, check=False)
        if res.returncode != 0:
            raise RuntimeError(f"Ghostscript txtwrite failed: {res.stderr}")
        page_matches = re.findall(r"^Page\s+(\d+)", res.stdout, re.MULTILINE)
        pages = int(page_matches[-1]) if page_matches else 0
        return out_txt.read_text(encoding="utf-8", errors="replace"), pages


def check_tex_safety(tex_root: pathlib.Path) -> list[str]:
    issues = []
    files = [tex_root / "resume.tex"] + sorted((tex_root / "sections").glob("*.tex"))
    forbidden = [
        (r"\\begin\{tabular", "Layout table (tabular) can scramble ATS column order"),
        (r"\\begin\{multicols", "Multi-column layout risks ATS reading-order errors"),
        (r"\\usepackage.*fontawesome", "Icon fonts often emit private-use Unicode glyphs"),
        (r"\\begin\{tikzpicture", "TikZ text boxes are frequently skipped by ATS parsers"),
    ]
    for f in files:
        if not f.exists():
            continue
        content = f.read_text(encoding="utf-8")
        for pat, msg in forbidden:
            if re.search(pat, content):
                issues.append(f"{f.name}: {msg}")
    resume_tex = (tex_root / "resume.tex").read_text(encoding="utf-8")
    if r"\pdfgentounicode=1" not in resume_tex:
        issues.append("resume.tex missing \\pdfgentounicode=1")
    if r"\pdfinterwordspaceon" not in resume_tex:
        issues.append("resume.tex missing \\pdfinterwordspaceon")
    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit resume.pdf for ATS readiness.")
    parser.add_argument("pdf", type=pathlib.Path, help="Path to compiled resume.pdf")
    parser.add_argument("--jd", type=pathlib.Path, default=None, help="Optional JD text file")
    args = parser.parse_args()

    pdf_path = args.pdf.resolve()
    tex_root = pdf_path.parent
    text, pages = extract_pdf_text(pdf_path)
    lower = re.sub(r"\s+", " ", text).lower()

    score = 0.0
    notes: list[str] = []

    # 1. Text extraction & spacing integrity (25 pts)
    long_merged = re.findall(r"\b[a-z]{24,}\b", lower)
    weird_chars = re.findall(r"[\ufffd\uf000-\uf8ff]", text)
    space_pts = 25.0
    if long_merged:
        ded = min(15.0, len(long_merged) * 3.0)
        space_pts -= ded
        notes.append(f"[-{ded:.1f}] Possible merged words (missing interword space): {long_merged[:5]}")
    if weird_chars:
        space_pts -= 10.0
        notes.append(f"[-10.0] Unmapped/PUA glyphs found: {len(weird_chars)}")
    if not re.search(r"features|verified|verification|framework|workflow|algorithms|specifications", lower):
        # Check f-ligature survival on words containing fi/fl/ff in this resume
        if "features" not in lower or "specifications" not in lower:
            space_pts -= 5.0
            notes.append("[-5.0] Potential f-ligature extraction issue")
    score += max(0.0, space_pts)

    # 2. Single-column & page compliance (20 pts)
    struct_pts = 20.0
    tex_issues = check_tex_safety(tex_root)
    if tex_issues:
        ded = min(12.0, len(tex_issues) * 4.0)
        struct_pts -= ded
        for iss in tex_issues:
            notes.append(f"[-4.0] {iss}")
    if pages < 1 or pages > 2:
        struct_pts -= 8.0
        notes.append(f"[-8.0] Page count is {pages} (expected 1-2 pages)")
    score += max(0.0, struct_pts)

    # 3. Standard sections & contact parsing (20 pts)
    sec_pts = 0.0
    expected_sections = [
        ("PROFESSIONAL SUMMARY", 3.0),
        ("TECHNICAL SKILLS", 3.0),
        ("PROFESSIONAL EXPERIENCE", 4.0),
        ("OPEN-SOURCE PROJECTS|PROJECTS", 2.0),
        ("EDUCATION", 2.0),
    ]
    for pat, pts in expected_sections:
        if re.search(pat, text):
            sec_pts += pts
        else:
            notes.append(f"[-{pts:.1f}] Missing standard section matching /{pat}/")

    contact_checks = [
        (r"[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}", 1.5, "email"),
        (r"\+?\d[\d\s-]{8,}\d", 1.5, "phone"),
        (r"linkedin\.com/in/", 1.5, "LinkedIn URL"),
        (r"github\.com/", 1.5, "GitHub URL"),
    ]
    for pat, pts, label in contact_checks:
        if re.search(pat, lower):
            sec_pts += pts
        else:
            notes.append(f"[-{pts:.1f}] Missing parseable {label}")
    score += min(20.0, sec_pts)

    # 4. Chronological & quantified signal density (15 pts)
    chron_pts = 15.0
    date_ranges = re.findall(
        r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+\d{4}\s*[–-]\s*(?:Present|(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+\d{4})",
        text,
    )
    if len(date_ranges) < 5:
        chron_pts -= 5.0
        notes.append(f"[-5.0] Only {len(date_ranges)} Month YYYY date ranges detected")
    metrics = re.findall(r"\b\d+(?:\.\d+)?%|\b\d[\d,]*\+|~\d+[KM]\b|\b\d+\s*ms\b", text)
    if len(metrics) < 12:
        chron_pts -= 5.0
        notes.append(f"[-5.0] Low quantified metric count ({len(metrics)} < 12)")
    score += max(0.0, chron_pts)

    # 5. Keyword coverage (20 pts)
    if args.jd and args.jd.exists():
        jd_lower = args.jd.read_text(encoding="utf-8").lower()
        target_kws = [kw for kw in TECH_TOKEN_BANK if re.search(r"\b" + re.escape(kw) + r"\b", jd_lower)]
        if not target_kws:
            target_kws = GENERIC_STAFF_KEYWORDS
    else:
        target_kws = GENERIC_STAFF_KEYWORDS

    matched = [kw for kw in target_kws if kw in lower]
    missing = [kw for kw in target_kws if kw not in lower]
    kw_ratio = len(matched) / len(target_kws) if target_kws else 1.0
    kw_pts = round(20.0 * kw_ratio, 1)
    if missing:
        notes.append(f"[Keywords] Missing {len(missing)}/{len(target_kws)}: {', '.join(missing[:12])}")
    score += kw_pts

    final_score = round(score, 1)
    status = "PASS" if final_score >= 95.0 else "FAIL"
    print(f"=== ATS Resume Audit ({status}: {final_score:.1f}% / 100%, threshold >= 95%) ===")
    print(f"Pages: {pages} | Metrics detected: {len(metrics)} | Date ranges: {len(date_ranges)} | Keywords: {len(matched)}/{len(target_kws)}")
    if notes:
        print("Details:")
        for n in notes:
            print(f"  {n}")
    return 0 if final_score >= 95.0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
