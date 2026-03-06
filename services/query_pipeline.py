"""
query_pipeline.py
-----------------
Step 4: Embed user query and retrieve top-k similar entries from FAISS.

Uses the LOCAL sinhala-farming-qa-model for embeddings (already cloned).
Falls back to all-MiniLM-L6-v2 if local model fails.
"""

import os
import sys
from typing import List, Dict, Any

import numpy as np
from sentence_transformers import SentenceTransformer

# Allow importing faiss_indexer from the vector_store package
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VECTOR_STORE_DIR = os.path.join(BASE_DIR, "vector_store")
sys.path.insert(0, VECTOR_STORE_DIR)
from faiss_indexer import FaissIndexer

# ─── Paths ────────────────────────────────────────────────────────────────────
INDEX_PATH = os.path.join(BASE_DIR, "vector_store", "faiss.index")
META_PATH  = os.path.join(BASE_DIR, "vector_store", "meta.pkl")

# Local sinhala model path (cloned from HuggingFace)
LOCAL_MODEL_PATH = os.path.join(BASE_DIR, "sinhala-farming-qa-model")
FALLBACK_MODEL   = "all-MiniLM-L6-v2"

TOP_K = 5

# ─── Singletons ───────────────────────────────────────────────────────────────
_model: SentenceTransformer | None = None
_indexer: FaissIndexer | None = None


def _get_model() -> SentenceTransformer:
    global _model
    if _model is None:
        # Try local sinhala model first
        if os.path.exists(LOCAL_MODEL_PATH):
            try:
                print(f"[INFO] Loading local model from '{LOCAL_MODEL_PATH}' …")
                _model = SentenceTransformer(LOCAL_MODEL_PATH)
                print("[INFO] ✅ Local sinhala model loaded.")
            except Exception as e:
                print(f"[WARN] Failed to load local model: {e}. Falling back to {FALLBACK_MODEL}.")
                _model = SentenceTransformer(FALLBACK_MODEL)
        else:
            print(f"[INFO] Loading fallback model: '{FALLBACK_MODEL}' …")
            _model = SentenceTransformer(FALLBACK_MODEL)
    return _model


def _get_indexer() -> FaissIndexer:
    global _indexer
    if _indexer is None:
        if not os.path.exists(INDEX_PATH) or not os.path.exists(META_PATH):
            # Auto-build the FAISS index if it doesn't exist
            print("[INFO] FAISS index not found. Auto-building …")
            _auto_build_index()
        _indexer = FaissIndexer()
        _indexer.load(INDEX_PATH, META_PATH)
    return _indexer


def _auto_build_index():
    """
    Auto-builds the FAISS index if qa_pairs.json exists but index does not.
    This prevents the app from crashing on first run.
    """
    import json, pickle
    QA_JSON = os.path.join(BASE_DIR, "data", "kcc_qa_pairs.json")
    EMBEDDINGS_PKL = os.path.join(BASE_DIR, "embeddings", "kcc_embeddings.pkl")

    if not os.path.exists(QA_JSON):
        raise FileNotFoundError(
            f"QA pairs not found at '{QA_JSON}'.\n"
            "Run these setup commands first:\n"
            "  python services/create_sample_dataset.py\n"
            "  python services/preprocess_data.py\n"
            "  python services/generate_embeddings.py\n"
            "  python vector_store/build_faiss.py"
        )

    # Load or generate embeddings
    if os.path.exists(EMBEDDINGS_PKL):
        with open(EMBEDDINGS_PKL, "rb") as f:
            records = pickle.load(f)
    else:
        # Generate fresh embeddings
        with open(QA_JSON, "r", encoding="utf-8") as f:
            pairs = json.load(f)
        model = _get_model()
        questions = [p["question"] for p in pairs]
        vectors = model.encode(questions, batch_size=64, show_progress_bar=True,
                               convert_to_numpy=True, normalize_embeddings=True)
        records = [
            {"embedding": vectors[i], "metadata": {"question": pairs[i]["question"],
                                                     "answer": pairs[i]["answer"]}}
            for i in range(len(pairs))
        ]
        os.makedirs(os.path.dirname(EMBEDDINGS_PKL), exist_ok=True)
        with open(EMBEDDINGS_PKL, "wb") as f:
            pickle.dump(records, f)

    indexer = FaissIndexer()
    indexer.add_records(records)
    os.makedirs(VECTOR_STORE_DIR, exist_ok=True)
    indexer.save(INDEX_PATH, META_PATH)
    print("[INFO] ✅ FAISS index auto-built and saved.")


def embed_query(question: str) -> np.ndarray:
    model = _get_model()
    return model.encode([question], convert_to_numpy=True, normalize_embeddings=True)[0]


def retrieve(question: str, top_k: int = TOP_K) -> List[Dict[str, Any]]:
    """
    Main entrypoint: embed question → search FAISS → return top-k results.
    """
    if not question.strip():
        raise ValueError("Question must not be empty.")
    query_vector = embed_query(question)
    indexer = _get_indexer()
    return indexer.search(query_vector, top_k=top_k)


def format_offline_answer(results: List[Dict[str, Any]]) -> str:
    if not results:
        return "No similar entries found in the database."
    lines = []
    for i, r in enumerate(results, 1):
        lines.append(f"**Result {i}** (similarity: {r['score']:.3f})")
        lines.append(f"Q: {r['question']}")
        lines.append(f"A: {r['answer']}\n")
    return "\n".join(lines).strip()


if __name__ == "__main__":
    test = "How to control aphids in mustard crop?"
    print(f"\n[TEST] Query: {test}\n")
    res = retrieve(test)
    print(format_offline_answer(res))
