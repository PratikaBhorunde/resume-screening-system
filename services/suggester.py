"""
suggester.py — Generate actionable, ATS-aware improvement suggestions.
"""


def generate_suggestions(
    score: float,
    found: list[str],
    missing: list[str],
    ats: float = 0.0,
) -> list[str]:
    """
    score  : BERT similarity 0.0–1.0
    found  : matched skills
    missing: missing skills from JD
    ats    : ATS keyword score 0–100
    Returns: up to 6 specific, actionable suggestions
    """
    tips = []
    pct = score * 100

    # ── Overall match ────────────────────────────────────────────────────
    if pct >= 80:
        tips.append("Excellent semantic match! Pin your most relevant project to the top of your resume and tailor your summary to this role specifically.")
    elif pct >= 65:
        tips.append("Good match. Mirror the exact phrasing from the job description in your bullet points — language alignment matters for both ATS and humans.")
    elif pct >= 45:
        tips.append("Moderate match. Rewrite your professional summary to use the JD's language verbatim. Add a 'Key Achievements' section with role-relevant metrics.")
    else:
        tips.append("Low semantic match. Consider whether this role aligns with your background, or significantly restructure your resume around this JD's keywords.")

    # ── ATS-specific ─────────────────────────────────────────────────────
    if ats < 35:
        tips.append(f"Low ATS score ({round(ats)}%). Your resume may get filtered before a human reads it. Integrate more exact keywords from the JD into your experience bullets.")
    elif ats < 60:
        tips.append(f"Moderate ATS score ({round(ats)}%). Sprinkle more JD keywords naturally into your work experience descriptions and skills section.")

    # ── Missing skills ───────────────────────────────────────────────────
    if missing:
        top = missing[:4]
        tips.append(f"Add these required skills to your resume (or sidebar skills list): {', '.join(top)}.")
        if len(missing) > 4:
            tips.append(f"{len(missing) - 4} more required skill(s) not detected — consider a short online course or side project to fill these gaps.")

    # ── Skills quantity ──────────────────────────────────────────────────
    if len(found) < 5:
        tips.append("Very few technical skills detected. Add a dedicated 'Technical Skills' section with technologies grouped by category (Languages, Frameworks, Tools).")
    elif len(found) >= 18:
        tips.append("Rich skills section! Ensure each listed skill is demonstrated in at least one bullet point — unsupported skill lists raise recruiter flags.")

    # ── General best practices ───────────────────────────────────────────
    if pct < 70:
        tips.append("Quantify your impact: replace vague bullets like 'worked on APIs' with 'Built 3 REST APIs serving 50k daily requests, reducing latency by 30%'.")

    return tips[:6]