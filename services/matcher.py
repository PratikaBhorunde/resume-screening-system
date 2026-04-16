"""
matcher.py — Find skills present in JD but missing from resume.
"""

def get_missing_skills(resume_skills: list[str], jd_skills: list[str]) -> list[str]:
    resume_set = {s.lower() for s in resume_skills}
    return [s for s in jd_skills if s.lower() not in resume_set]