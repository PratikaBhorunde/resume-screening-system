"""
gpt.py — GPT/Claude powered deep resume feedback.
Supports OpenAI (GPT-4) and Anthropic (Claude) APIs.
"""

import json


def get_gpt_feedback(
    resume_text: str,
    job_description: str,
    score: float,
    found_skills: list[str],
    missing_skills: list[str],
    api_key: str,
    provider: str = "OpenAI (GPT-4)",
) -> str:
    """
    Generate detailed AI feedback for a candidate using GPT-4 or Claude.
    Returns formatted feedback string.
    Falls back to rule-based feedback if API call fails.
    """
    if not api_key or not api_key.strip():
        return _rule_based_feedback(score, found_skills, missing_skills)

    prompt = _build_prompt(resume_text, job_description, score, found_skills, missing_skills)

    try:
        if "Anthropic" in provider:
            return _call_claude(prompt, api_key)
        else:
            return _call_openai(prompt, api_key)
    except Exception as e:
        return f"⚠️ API call failed: {str(e)[:100]}\n\n" + _rule_based_feedback(score, found_skills, missing_skills)


def _build_prompt(resume_text, jd, score, found, missing) -> str:
    # Truncate to avoid token limits
    resume_snippet = resume_text[:3000]
    jd_snippet     = jd[:1500]
    return f"""You are an expert HR analyst and resume coach. Analyze this candidate's resume against the job description and give detailed, actionable feedback.

MATCH SCORE: {score}%
MATCHED SKILLS: {', '.join(found[:15])}
MISSING SKILLS: {', '.join(missing[:10])}

JOB DESCRIPTION (excerpt):
{jd_snippet}

RESUME (excerpt):
{resume_snippet}

Provide feedback in these sections:
1. **Overall Assessment** (2-3 sentences)
2. **Key Strengths** (3 bullet points)
3. **Critical Gaps** (2-3 specific things to fix)
4. **Top 3 Actionable Steps** to improve this resume for this role
5. **Hire Recommendation**: Strong Yes / Yes / Maybe / No — with a one-line reason

Be specific, direct, and constructive. Avoid generic advice."""


def _call_openai(prompt: str, api_key: str) -> str:
    import urllib.request
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}",
    }
    body = json.dumps({
        "model": "gpt-4o-mini",
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": 600,
        "temperature": 0.4,
    }).encode()
    req  = urllib.request.Request("https://api.openai.com/v1/chat/completions",
                                   data=body, headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read())
    return data["choices"][0]["message"]["content"]


def _call_claude(prompt: str, api_key: str) -> str:
    import urllib.request
    headers = {
        "Content-Type": "application/json",
        "x-api-key": api_key,
        "anthropic-version": "2023-06-01",
    }
    body = json.dumps({
        "model": "claude-haiku-4-5-20251001",
        "max_tokens": 600,
        "messages": [{"role": "user", "content": prompt}],
    }).encode()
    req  = urllib.request.Request("https://api.anthropic.com/v1/messages",
                                   data=body, headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read())
    return data["content"][0]["text"]


def _rule_based_feedback(score: float, found: list[str], missing: list[str]) -> str:
    """Fallback when no API key is provided."""
    assessment = (
        "Strong candidate with high relevance to the role."   if score >= 75 else
        "Decent candidate with room for targeted improvement." if score >= 50 else
        "Significant gaps exist between the resume and role requirements."
    )
    hire = (
        "**Hire Recommendation: Strong Yes** — Proceed to interview."  if score >= 75 else
        "**Hire Recommendation: Maybe** — Review gaps before deciding." if score >= 50 else
        "**Hire Recommendation: No** — Resume does not meet requirements."
    )
    missing_str = ', '.join(missing[:5]) if missing else "None detected"
    found_str   = ', '.join(found[:5]) if found else "None detected"

    return f"""**Overall Assessment**
{assessment}

**Key Strengths**
• Matched skills: {found_str}
• Resume aligns {'well' if score >= 60 else 'partially'} with the job description semantics
• {'Broad technical profile' if len(found) > 10 else 'Focused skill set'}

**Critical Gaps**
• Missing required skills: {missing_str}
• {'ATS optimization needed — add more JD keywords' if score < 60 else 'Minor alignment improvements possible'}

**Top 3 Actionable Steps**
1. Add missing skills ({missing_str}) to your resume or sidebar
2. Rewrite bullets to mirror exact JD language
3. Quantify achievements with numbers and impact

{hire}

_(Enable GPT feedback with a real API key for deeper AI analysis)_"""