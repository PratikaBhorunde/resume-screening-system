"""
analyzer.py — Advanced resume analysis utilities.
Extracts: ATS score, years of experience, GitHub, email, phone, keyword density.
"""

import re
from collections import Counter


# ─── ATS Score ────────────────────────────────────────────────────────────────

def compute_ats_score(resume_text: str, job_description: str) -> float:
    """
    ATS score: percentage of significant JD keywords present in the resume.
    Filters out stopwords and very short words.
    Returns 0–100 float.
    """
    stopwords = {
        "the","a","an","and","or","but","in","on","at","to","for","of","with",
        "by","from","as","is","was","are","were","be","been","being","have",
        "has","had","do","does","did","will","would","could","should","may",
        "might","shall","can","need","must","about","than","into","through",
        "during","before","after","above","below","between","each","few",
        "more","most","other","some","such","no","not","only","own","same",
        "so","then","too","very","just","that","this","these","those","we",
        "our","you","your","their","they","he","she","it","its","we","us",
        "experience","work","using","able","good","strong","knowledge",
        "excellent","team","looking","position","role","join","company",
    }

    def clean_words(text):
        words = re.findall(r'\b[a-zA-Z][a-zA-Z0-9+#.]*\b', text.lower())
        return [w for w in words if w not in stopwords and len(w) > 2]

    jd_words    = clean_words(job_description)
    resume_words= set(clean_words(resume_text))

    if not jd_words:
        return 0.0

    # Weight by JD frequency — important words matter more
    jd_freq = Counter(jd_words)
    total_weight = sum(jd_freq.values())
    matched_weight = sum(freq for word, freq in jd_freq.items() if word in resume_words)

    return round((matched_weight / total_weight) * 100, 1)


# ─── Experience Years ─────────────────────────────────────────────────────────

def extract_experience_years(text: str) -> int | None:
    """
    Extract years of experience from resume text using regex patterns.
    Returns integer years or None if not found.
    """
    patterns = [
        r'(\d+)\+?\s*years?\s*of\s*(professional\s*)?(experience|exp)',
        r'(\d+)\+?\s*years?\s*(in|of)\s*\w+',
        r'experience\s*:?\s*(\d+)\+?\s*years?',
        r'(\d+)\+?\s*yrs?\s*(of\s*)?(experience|exp)',
    ]
    for pat in patterns:
        m = re.search(pat, text.lower())
        if m:
            try:
                return int(m.group(1))
            except (IndexError, ValueError):
                continue

    # Try date range inference: find years like 2019–2023
    years = re.findall(r'\b(20\d{2}|19\d{2})\b', text)
    if len(years) >= 2:
        years_int = sorted(set(int(y) for y in years))
        span = years_int[-1] - years_int[0]
        if 0 < span <= 40:
            return span

    return None


# ─── GitHub ───────────────────────────────────────────────────────────────────

def extract_github(text: str) -> str | None:
    """Extract GitHub profile URL from text."""
    m = re.search(r'github\.com/([a-zA-Z0-9\-_]+)', text, re.IGNORECASE)
    if m:
        username = m.group(1)
        # Filter generic words that aren't usernames
        if username.lower() not in {"features","topics","trending","explore","marketplace"}:
            return f"github.com/{username}"
    return None


# ─── Email ────────────────────────────────────────────────────────────────────

def extract_email(text: str) -> str | None:
    """Extract first email address found in text."""
    m = re.search(r'[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}', text)
    return m.group(0).lower() if m else None


# ─── Phone ────────────────────────────────────────────────────────────────────

def extract_phone(text: str) -> str | None:
    """Extract first phone number found in text."""
    patterns = [
        r'\+?\d[\d\s\-().]{8,14}\d',
        r'\b\d{3}[\s.\-]?\d{3}[\s.\-]?\d{4}\b',
        r'\(\d{3}\)\s*\d{3}[\s.\-]?\d{4}',
        r'\b\d{10}\b',
    ]
    for pat in patterns:
        m = re.search(pat, text)
        if m:
            phone = re.sub(r'\s+', ' ', m.group(0).strip())
            if len(re.sub(r'\D', '', phone)) >= 7:
                return phone
    return None


# ─── Keyword Density ──────────────────────────────────────────────────────────

def compute_keyword_density(text: str, top_n: int = 15) -> dict[str, int]:
    """
    Compute frequency of meaningful keywords in text.
    Returns dict of {word: count} for top N words.
    """
    stopwords = {
        "the","a","an","and","or","but","in","on","at","to","for","of","with",
        "by","from","as","is","was","are","were","be","been","have","has","had",
        "do","does","did","will","would","could","should","may","might","can",
        "about","than","into","through","during","before","after","each","more",
        "most","other","some","such","no","not","only","same","so","then","too",
        "very","just","that","this","these","those","we","our","you","your",
        "their","they","he","she","it","its","us","i","me","my","am","work",
        "also","well","new","high","help","make","use","used","good","able",
        "experience","strong","excellent","team","looking","position","role",
    }
    words = re.findall(r'\b[a-zA-Z][a-zA-Z0-9+#.]*\b', text.lower())
    filtered = [w for w in words if w not in stopwords and len(w) > 3]
    return dict(Counter(filtered).most_common(top_n))