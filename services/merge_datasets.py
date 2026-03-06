"""
merge_datasets.py
-----------------
Merges multiple source datasets into a single unified kcc_qa_pairs.json
that is fed into the embedding + FAISS pipeline.

Supported source files (add more as needed):
    data/plantvillage_raw.json     — from download_plantvillage.py
    data/raw_kcc.csv               — KCC Farmer Q&A dataset (optional)
    data/farmer_qa_raw.json        — any additional JSON dataset (optional)
    data/multilingual_raw.json     — multilingual dataset (optional, future)

Output:
    data/clean_kcc.csv
    data/kcc_qa_pairs.json         — unified QA pairs for all downstream steps

Run after all individual datasets have been downloaded/placed:
    python services/merge_datasets.py
"""

import os
import re
import json
import pandas as pd
from typing import List, Dict

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ─── Input sources ────────────────────────────────────────────────────────────
# Each entry: (file_path, file_type, description)
# file_type: "json" | "csv"
# For CSV: specify correct column names in the loader below.
SOURCES = [
    # PlantVillage (crop disease dataset)
    (os.path.join(BASE_DIR, "data", "plantvillage_raw.json"),  "json", "PlantVillage"),
    (os.path.join(BASE_DIR, "data", "sinhala_qa_raw.json"),    "json", "SinhalaQA"),
    # KCC Farmer Q&A (optional — if you have raw_kcc.csv)
    (os.path.join(BASE_DIR, "data", "raw_kcc.csv"),            "csv",  "KCC"),
    # Additional JSON datasets (drop files here and add entries)
    (os.path.join(BASE_DIR, "data", "farmer_qa_raw.json"),     "json", "FarmerQA"),
    (os.path.join(BASE_DIR, "data", "multilingual_raw.json"),  "json", "Multilingual"),
]

# CSV column mappings: dataset_name → (question_col, answer_col)
CSV_COLUMN_MAP = {
    "KCC": ("QueryText", "KccAns"),
}

# ─── Output paths ─────────────────────────────────────────────────────────────
CLEAN_CSV = os.path.join(BASE_DIR, "data", "clean_kcc.csv")
QA_JSON   = os.path.join(BASE_DIR, "data", "kcc_qa_pairs.json")


def clean_text(text: str) -> str:
    """Normalise whitespace and strip non-printable characters."""
    if not isinstance(text, str):
        return ""
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"[^\x20-\x7E\u0900-\u097F]", "", text)
    return text.strip()


# ─── Loaders ──────────────────────────────────────────────────────────────────

def load_json_source(path: str, source_name: str) -> List[Dict[str, str]]:
    """Load any JSON file that has list-of-dicts with 'question'/'answer' keys."""
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    records = []
    skipped = 0
    for row in data:
        q = clean_text(str(row.get("question", row.get("Question", ""))))
        a = clean_text(str(row.get("answer",   row.get("Answer",   ""))))
        if q and a:
            records.append({"question": q, "answer": a, "source": source_name})
        else:
            skipped += 1

    print(f"  ✅  {source_name}: {len(records)} valid pairs  ({skipped} skipped)")
    return records


def load_csv_source(path: str, source_name: str) -> List[Dict[str, str]]:
    """Load a CSV file using the column mapping defined in CSV_COLUMN_MAP."""
    q_col, a_col = CSV_COLUMN_MAP.get(source_name, ("question", "answer"))

    for enc in ("utf-8", "latin-1", "cp1252"):
        try:
            df = pd.read_csv(path, encoding=enc, low_memory=False)
            break
        except UnicodeDecodeError:
            continue
    else:
        print(f"  ❌  {source_name}: could not decode '{path}'")
        return []

    if q_col not in df.columns or a_col not in df.columns:
        print(
            f"  ❌  {source_name}: columns '{q_col}'/'{a_col}' not found. "
            f"Available: {list(df.columns)}"
        )
        return []

    df = df[[q_col, a_col]].dropna()
    records = []
    for _, row in df.iterrows():
        q = clean_text(str(row[q_col]))
        a = clean_text(str(row[a_col]))
        if q and a:
            records.append({"question": q, "answer": a, "source": source_name})

    print(f"  ✅  {source_name}: {len(records)} valid pairs")
    return records


# ─── Main ─────────────────────────────────────────────────────────────────────

def merge_all_sources() -> List[Dict[str, str]]:
    """Load all available sources and return merged, deduplicated QA pairs."""
    all_records: List[Dict[str, str]] = []

    for path, file_type, name in SOURCES:
        if not os.path.exists(path):
            print(f"  ⏭️  {name}: file not found (skipping) — {path}")
            continue

        print(f"\n[Loading] {name} from '{os.path.basename(path)}' …")
        if file_type == "json":
            records = load_json_source(path, name)
        elif file_type == "csv":
            records = load_csv_source(path, name)
        else:
            print(f"  ❌  Unknown file type '{file_type}' for {name}")
            records = []

        all_records.extend(records)

    return all_records


def deduplicate(records: List[Dict[str, str]]) -> List[Dict[str, str]]:
    """Remove duplicate questions (case-insensitive)."""
    seen = set()
    unique = []
    for r in records:
        key = r["question"].lower().strip()
        if key not in seen:
            seen.add(key)
            unique.append(r)
    return unique


def save_outputs(records: List[Dict[str, str]]) -> None:
    os.makedirs(os.path.dirname(CLEAN_CSV), exist_ok=True)

    df = pd.DataFrame(records)
    df.to_csv(CLEAN_CSV, index=False, encoding="utf-8")
    print(f"\n[INFO] Saved clean CSV     → {CLEAN_CSV}")

    # Save only question/answer for the embedding pipeline
    qa_pairs = [{"question": r["question"], "answer": r["answer"]} for r in records]
    with open(QA_JSON, "w", encoding="utf-8") as f:
        json.dump(qa_pairs, f, ensure_ascii=False, indent=2)
    print(f"[INFO] Saved unified JSON  → {QA_JSON}  ({len(qa_pairs)} pairs)")

    # Print breakdown by source
    src_counts = {}
    for r in records:
        src_counts[r.get("source", "Unknown")] = src_counts.get(r.get("source", "Unknown"), 0) + 1
    print("\n[INFO] Dataset breakdown:")
    for src, count in src_counts.items():
        print(f"       {src:20s}  {count:>6,} pairs")


def main():
    print("=" * 55)
    print("  Kisan AI Assistant — Dataset Merger")
    print("=" * 55)

    all_records = merge_all_sources()

    if not all_records:
        print(
            "\n[ERROR] No records loaded from any source.\n"
            "Make sure at least one dataset file exists:\n"
            "  data/plantvillage_raw.json  → run download_plantvillage.py\n"
            "  data/raw_kcc.csv            → place your KCC CSV file here\n"
        )
        return

    print(f"\n[INFO] Total before deduplication: {len(all_records):,}")
    unique = deduplicate(all_records)
    print(f"[INFO] Total after  deduplication: {len(unique):,}")

    save_outputs(unique)
    print("\n[DONE] Merge complete. Next step:")
    print("  python services/generate_embeddings.py")


if __name__ == "__main__":
    main()
