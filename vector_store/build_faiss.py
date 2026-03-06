"""
build_faiss.py
--------------
Step 3: Build (or rebuild) the FAISS vector index from saved embeddings.

Reads  : embeddings/kcc_embeddings.pkl
Writes : vector_store/faiss.index
         vector_store/meta.pkl
"""

import os
import sys
import pickle

# Allow importing faiss_indexer from the same directory
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from faiss_indexer import FaissIndexer

# ─── Paths ────────────────────────────────────────────────────────────────────
BASE_DIR       = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EMBEDDINGS_PKL = os.path.join(BASE_DIR, "embeddings", "kcc_embeddings.pkl")
INDEX_PATH     = os.path.join(BASE_DIR, "vector_store", "faiss.index")
META_PATH      = os.path.join(BASE_DIR, "vector_store", "meta.pkl")


def load_embeddings(path: str):
    """Load the pickle file produced by generate_embeddings.py."""
    if not os.path.exists(path):
        raise FileNotFoundError(
            f"Embeddings file not found at '{path}'.\n"
            "Run services/generate_embeddings.py first."
        )
    with open(path, "rb") as f:
        records = pickle.load(f)
    print(f"[INFO] Loaded {len(records)} embedding records from '{path}'.")
    return records


def main():
    # 1. Load embeddings
    records = load_embeddings(EMBEDDINGS_PKL)

    # 2. Build FAISS index
    indexer = FaissIndexer()
    indexer.add_records(records)

    # 3. Persist
    indexer.save(INDEX_PATH, META_PATH)
    print("[DONE] FAISS index built and saved successfully.")


if __name__ == "__main__":
    main()
