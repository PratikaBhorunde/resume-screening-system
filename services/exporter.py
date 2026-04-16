"""
exporter.py — Export results as JSON, CSV, or plain text report.
"""
import json
import pandas as pd
from datetime import datetime


def to_json(results: list[dict]) -> str:
    export = []
    for i, r in enumerate(results):
        export.append({
            "rank":         i + 1,
            "name":         r["name"],
            "file":         r["filename"],
            "composite_score": r["score"],
            "bert_score":   r["bert"],
            "ats_score":    r["ats"],
            "skill_coverage": r["skill_pct"],
            "skills_found": r["skills"],
            "skills_missing": r["missing"],
            "experience_years": r["exp_years"],
            "github":       r["github"],
            "email":        r["email"],
            "suggestions":  r["suggestions"],
        })
    return json.dumps(export, indent=2)


def to_csv(results: list[dict]) -> str:
    rows = []
    for i, r in enumerate(results):
        rows.append({
            "Rank":             i + 1,
            "Candidate":        r["name"],
            "File":             r["filename"],
            "Composite (%)":    r["score"],
            "BERT (%)":         r["bert"],
            "ATS (%)":          r["ats"],
            "Skill Cover (%)":  r["skill_pct"],
            "Skills Found":     ", ".join(r["skills"]),
            "Skills Missing":   ", ".join(r["missing"]),
            "Experience (yrs)": r["exp_years"] or "?",
            "GitHub":           r["github"] or "–",
            "Email":            r["email"] or "–",
            "Suggestions":      " | ".join(r["suggestions"]),
        })
    return pd.DataFrame(rows).to_csv(index=False)


def to_pdf_report(results: list[dict]) -> str:
    """Generate a plain-text report (save as .txt; user can convert to PDF)."""
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    lines = [
        "=" * 65,
        "  TALENTLENS — AI RESUME SCREENING REPORT",
        f"  Generated: {now}",
        "=" * 65,
        "",
        f"Total Candidates: {len(results)}",
        f"Qualified (≥60%): {sum(1 for r in results if r['score'] >= 60)}",
        f"Average Score:    {round(sum(r['score'] for r in results)/len(results), 1)}%",
        f"Top Candidate:    {results[0]['name']} ({results[0]['score']}%)",
        "",
    ]
    for i, r in enumerate(results):
        medal = ["#1 🥇", "#2 🥈", "#3 🥉"][i] if i < 3 else f"#{i+1}"
        lines += [
            "-" * 65,
            f"  RANK {medal}  —  {r['name']}",
            f"  File: {r['filename']}",
            "-" * 65,
            f"  Composite Score : {r['score']}%",
            f"  BERT Similarity : {r['bert']}%",
            f"  ATS Score       : {r['ats']}%",
            f"  Skill Coverage  : {r['skill_pct']}%",
            f"  Experience      : {r['exp_years'] or 'Unknown'} yrs",
            f"  GitHub          : {r['github'] or 'Not found'}",
            f"  Email           : {r['email'] or 'Not found'}",
            "",
            f"  Matched Skills  : {', '.join(r['skills']) or 'None'}",
            f"  Missing Skills  : {', '.join(r['missing']) or 'None'}",
            "",
            "  Suggestions:",
        ]
        for tip in r["suggestions"]:
            lines.append(f"    → {tip}")
        lines.append("")

    lines += ["=" * 65, "  END OF REPORT — TalentLens AI Resume Intelligence", "=" * 65]
    return "\n".join(lines)