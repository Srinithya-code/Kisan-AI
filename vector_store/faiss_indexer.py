"""
faiss_indexer.py
----------------
Reusable FAISS index class used by both build_faiss.py and query_pipeline.py.

Vector dimension: 384  (all-MiniLM-L6-v2 output)
Index type      : IndexFlatIP  (inner-product / cosine similarity for
                                unit-normalised vectors)
"""

import os
import pickle
from typing import List, Dict, Any, Tuple

import numpy as np
import faiss


VECTOR_DIM = 384


class FaissIndexer:
    """
    Encapsulates building and searching a FAISS flat inner-product index.
    """

    def __init__(self) -> None:
        # IndexFlatIP ranks by dot-product; with unit-normalised vectors
        # this equals cosine similarity.
        self.index: faiss.IndexFlatIP = faiss.IndexFlatIP(VECTOR_DIM)
        self.metadata: List[Dict[str, str]] = []

    # ── Building ──────────────────────────────────────────────────────────────

    def add_records(self, records: List[Dict[str, Any]]) -> None:
        """
        Add embedding records to the index.

        Each record must have:
            {
              "embedding": np.ndarray [VECTOR_DIM],
              "metadata":  {"question": str, "answer": str}
            }
        """
        vectors = np.array(
            [r["embedding"] for r in records], dtype=np.float32
        )
        # Safety: (re-)normalise so inner-product == cosine similarity
        faiss.normalize_L2(vectors)

        self.index.add(vectors)
        self.metadata.extend([r["metadata"] for r in records])
        print(f"[INFO] Added {len(records)} vectors. Total: {self.index.ntotal}")

    # ── Persistence ───────────────────────────────────────────────────────────

    def save(self, index_path: str, meta_path: str) -> None:
        """Persist the FAISS index and metadata to disk."""
        os.makedirs(os.path.dirname(index_path), exist_ok=True)
        faiss.write_index(self.index, index_path)
        with open(meta_path, "wb") as f:
            pickle.dump(self.metadata, f, protocol=pickle.HIGHEST_PROTOCOL)
        print(f"[INFO] Saved FAISS index  → '{index_path}'")
        print(f"[INFO] Saved metadata     → '{meta_path}'")

    def load(self, index_path: str, meta_path: str) -> None:
        """Load a previously-saved FAISS index and metadata from disk."""
        if not os.path.exists(index_path):
            raise FileNotFoundError(f"FAISS index not found: '{index_path}'")
        if not os.path.exists(meta_path):
            raise FileNotFoundError(f"Metadata file not found: '{meta_path}'")

        self.index = faiss.read_index(index_path)
        with open(meta_path, "rb") as f:
            self.metadata = pickle.load(f)
        print(f"[INFO] Loaded FAISS index ({self.index.ntotal} vectors) from '{index_path}'")

    # ── Searching ─────────────────────────────────────────────────────────────

    def search(
        self, query_vector: np.ndarray, top_k: int = 5
    ) -> List[Dict[str, Any]]:
        """
        Find the top-k most similar entries for a query embedding.

        Parameters
        ----------
        query_vector : np.ndarray  shape [VECTOR_DIM] or [1, VECTOR_DIM]
        top_k        : number of results to return

        Returns
        -------
        List of dicts: [{"score": float, "question": str, "answer": str}, ...]
        """
        # Ensure shape is (1, VECTOR_DIM) and dtype float32
        vec = np.array(query_vector, dtype=np.float32).reshape(1, VECTOR_DIM)
        faiss.normalize_L2(vec)

        scores, indices = self.index.search(vec, top_k)

        results = []
        for score, idx in zip(scores[0], indices[0]):
            if idx == -1:          # FAISS returns -1 when fewer results exist
                continue
            entry = dict(self.metadata[idx])
            entry["score"] = float(score)
            results.append(entry)

        return results
