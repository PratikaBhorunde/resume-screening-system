"""
embedder.py — BERT cosine similarity using sentence-transformers.
Model cached with @st.cache_resource — loads once per session.
"""
import streamlit as st
import numpy as np


@st.cache_resource(show_spinner=False)
def load_model():
    from sentence_transformers import SentenceTransformer
    return SentenceTransformer("all-MiniLM-L6-v2")


def compute_similarity(resume_text: str, job_description: str) -> float:
    try:
        from sklearn.metrics.pairwise import cosine_similarity
        model = load_model()
        embeddings = model.encode([resume_text, job_description])
        score = cosine_similarity([embeddings[0]], [embeddings[1]])[0][0]
        return float(np.clip(score, 0.0, 1.0))
    except Exception:
        return _keyword_fallback(resume_text, job_description)


def _keyword_fallback(text1: str, text2: str) -> float:
    words1 = set(text1.lower().split())
    words2 = set(text2.lower().split())
    if not words2:
        return 0.0
    return len(words1 & words2) / len(words2)