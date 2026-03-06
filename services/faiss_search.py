"""
faiss_search.py
---------------
Thin wrapper around query_pipeline.retrieve() for use by app.py.
Provides a clean, importable interface for FAISS-based QA retrieval.
"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from query_pipeline import retrieve  # noqa: E402

def search(question: str, top_k: int = 5) -> list[dict]:
    """
    Search the FAISS vector store for the top_k most similar QA pairs.

    Parameters
    ----------
    question : Farmer's question (plain text).
    top_k    : Number of results to return (default 5).

    Returns
    -------
    List of dicts: [{"score": float, "question": str, "answer": str}, ...]
    """
    return retrieve(question, top_k=top_k)
