"""
generate_embeddings.py
-----------------------
Step 2: Convert QA pair questions into dense vector embeddings using
sentence-transformers and persist them for FAISS indexing.

Output:
  embeddings/kcc_embeddings.pkl  — list of {embedding, metadata} dicts
"""

import os
import json
import pickle
from typing import List, Dict, Any

import numpy as np
from sentence_transformers import SentenceTransformer

# ─── Paths ────────────────────────────────────────────────────────────────────
BASE_DIR       = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QA_JSON        = os.path.join(BASE_DIR, "data", "kcc_qa_pairs.json")
EMBEDDINGS_PKL = os.path.join(BASE_DIR, "embeddings", "kcc_embeddings.pkl")

# ─── Model ────────────────────────────────────────────────────────────────────
MODEL_NAME  = "all-MiniLM-L6-v2"   # 384-dimensional embeddings
BATCH_SIZE  = 256                   # adjust based on available RAM


def load_qa_pairs(path: str) -> List[Dict[str, str]]:
    """Load the JSON file produced by preprocess_data.py."""
    if not os.path.exists(path):
        raise FileNotFoundError(
            f"QA pairs file not found at '{path}'.\n"
            "Run services/preprocess_data.py first."
        )
    with open(path, "r", encoding="utf-8") as f:
        pairs = json.load(f)
    print(f"[INFO] Loaded {len(pairs)} QA pairs from '{path}'.")
    return pairs


def generate_embeddings(
    pairs: List[Dict[str, str]],
    model: SentenceTransformer,
) -> List[Dict[str, Any]]:
    """
    Encode each question into a vector and pair it with its metadata.

    Returns a list of dicts:
        {
            "embedding": np.ndarray (shape: [384]),
            "metadata":  {"question": str, "answer": str}
        }
    """
    questions = [p["question"] for p in pairs]

    print(f"[INFO] Encoding {len(questions)} questions with '{MODEL_NAME}' …")
    # encode() returns shape (N, 384) as float32 numpy array
    vectors: np.ndarray = model.encode(
        questions,
        batch_size=BATCH_SIZE,
        show_progress_bar=True,
        convert_to_numpy=True,
        normalize_embeddings=True,   # unit-norm → cosine ≡ dot product
    )

    records = []
    for idx, pair in enumerate(pairs):
        records.append(
            {
                "embedding": vectors[idx],        # np.ndarray [384]
                "metadata": {
                    "question": pair["question"],
                    "answer":   pair["answer"],
                },
            }
        )

    print(f"[INFO] Generated {len(records)} embedding records.")
    return records


def save_embeddings(records: List[Dict[str, Any]], path: str) -> None:
    """Persist embedding records to a pickle file."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        pickle.dump(records, f, protocol=pickle.HIGHEST_PROTOCOL)
    size_mb = os.path.getsize(path) / (1024 * 1024)
    print(f"[INFO] Saved embeddings → '{path}'  ({size_mb:.2f} MB)")


def main():
    # 1. Load QA pairs
    pairs = load_qa_pairs(QA_JSON)

    # 2. Load embedding model (downloads on first run)
    print(f"[INFO] Loading SentenceTransformer model: '{MODEL_NAME}' …")
    model = SentenceTransformer(MODEL_NAME)

    # 3. Generate embeddings
    records = generate_embeddings(pairs, model)

    # 4. Save
    save_embeddings(records, EMBEDDINGS_PKL)
    print("[DONE] Embedding generation complete.")


if __name__ == "__main__":
    main()
