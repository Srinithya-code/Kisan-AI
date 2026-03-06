"""
preprocess_data.py
------------------
Step 1: Load and clean the raw KCC (Kisan Call Centre) dataset.
Outputs:
  - data/clean_kcc.csv       : Cleaned CSV with question/answer columns
  - data/kcc_qa_pairs.json   : JSON list of {question, answer} dicts
"""

import os
import re
import json
import pandas as pd

# ─── Paths ────────────────────────────────────────────────────────────────────
BASE_DIR  = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_CSV   = os.path.join(BASE_DIR, "data", "raw_kcc.csv")
CLEAN_CSV = os.path.join(BASE_DIR, "data", "clean_kcc.csv")
QA_JSON   = os.path.join(BASE_DIR, "data", "kcc_qa_pairs.json")

# ─── Column names (adjust if your CSV uses different headers) ─────────────────
QUERY_COL  = "QueryText"   # the farmer's question
ANSWER_COL = "KccAns"      # the expert's answer

# Optional metadata columns to retain in the clean CSV
OPTIONAL_COLS = ["StateName", "DistrictName", "Crop", "QueryType"]


def clean_text(text: str) -> str:
    """Remove extra whitespace, newlines, and non-printable characters."""
    if not isinstance(text, str):
        return ""
    text = re.sub(r"\s+", " ", text)          # collapse whitespace / newlines
    text = re.sub(r"[^\x20-\x7E\u0900-\u097F]", "", text)  # keep ASCII + Devanagari
    return text.strip()


def load_raw_dataset(path: str) -> pd.DataFrame:
    """Load the raw CSV, trying multiple encodings."""
    for enc in ("utf-8", "latin-1", "cp1252"):
        try:
            df = pd.read_csv(path, encoding=enc, low_memory=False)
            print(f"[INFO] Loaded '{path}' with encoding={enc}  shape={df.shape}")
            return df
        except UnicodeDecodeError:
            continue
    raise RuntimeError(f"Could not decode '{path}' with any supported encoding.")


def preprocess(df: pd.DataFrame) -> pd.DataFrame:
    """
    Select relevant columns, drop nulls, and clean text.
    Returns a DataFrame with at least 'question' and 'answer' columns.
    """
    # Validate mandatory columns exist
    for col in (QUERY_COL, ANSWER_COL):
        if col not in df.columns:
            raise ValueError(
                f"Column '{col}' not found in dataset. "
                f"Available columns: {list(df.columns)}"
            )

    # Keep mandatory + any optional columns that happen to be present
    keep = [QUERY_COL, ANSWER_COL] + [c for c in OPTIONAL_COLS if c in df.columns]
    df = df[keep].copy()

    # Drop rows where question or answer is missing
    df.dropna(subset=[QUERY_COL, ANSWER_COL], inplace=True)

    # Clean text fields
    df[QUERY_COL]  = df[QUERY_COL].apply(clean_text)
    df[ANSWER_COL] = df[ANSWER_COL].apply(clean_text)

    # Drop rows that became empty after cleaning
    df = df[(df[QUERY_COL] != "") & (df[ANSWER_COL] != "")]

    # Rename to standard column names
    df.rename(columns={QUERY_COL: "question", ANSWER_COL: "answer"}, inplace=True)

    # Drop duplicate questions (keep first occurrence)
    df.drop_duplicates(subset=["question"], inplace=True)
    df.reset_index(drop=True, inplace=True)

    print(f"[INFO] Clean dataset: {len(df)} rows after preprocessing.")
    return df


def save_outputs(df: pd.DataFrame) -> None:
    """Save cleaned CSV and JSON QA pairs."""
    os.makedirs(os.path.dirname(CLEAN_CSV), exist_ok=True)

    # Save clean CSV
    df.to_csv(CLEAN_CSV, index=False, encoding="utf-8")
    print(f"[INFO] Saved clean CSV  → {CLEAN_CSV}")

    # Build QA pairs list and save as JSON
    qa_pairs = df[["question", "answer"]].to_dict(orient="records")
    with open(QA_JSON, "w", encoding="utf-8") as f:
        json.dump(qa_pairs, f, ensure_ascii=False, indent=2)
    print(f"[INFO] Saved QA JSON   → {QA_JSON}  ({len(qa_pairs)} pairs)")


def main():
    if not os.path.exists(RAW_CSV):
        raise FileNotFoundError(
            f"Raw dataset not found at '{RAW_CSV}'.\n"
            "Please place your KCC CSV file at data/raw_kcc.csv and re-run."
        )

    df_raw   = load_raw_dataset(RAW_CSV)
    df_clean = preprocess(df_raw)
    save_outputs(df_clean)
    print("[DONE] Preprocessing complete.")


if __name__ == "__main__":
    main()
