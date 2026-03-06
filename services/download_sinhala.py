"""
download_sinhala.py
-------------------
Downloads the Sinhala Farming QA dataset from Hugging Face.

Run ONCE before preprocessing:
    python services/download_sinhala.py

Requires:
    pip install huggingface_hub
    huggingface-cli login   (use your HF Access Token)

Output:
    data/sinhala_qa_raw.json
"""

import os
import json

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_PATH = os.path.join(BASE_DIR, "data", "sinhala_qa_raw.json")

DATASET_ID = "Janani-Withana/sinhala-farming-qa-model"


def try_download() -> list[dict] | None:
    """Download using datasets library."""
    try:
        from datasets import load_dataset
    except ImportError:
        raise ImportError(
            "The 'datasets' library is not installed.\n"
            "Run: pip install datasets huggingface_hub"
        )
    
    try:
        print(f"[INFO] Trying dataset: '{DATASET_ID}' (split='train') …")
        ds = load_dataset(DATASET_ID, split="train", trust_remote_code=True)
        print(f"[INFO] ✅ Successfully loaded '{DATASET_ID}' — {len(ds)} rows")
        
        # Extract QA pairs based on typical columns
        records = []
        for row in ds:
            # Map columns - adjust if the actual dataset uses different names
            q = str(row.get("question", row.get("instruction", row.get("input", "")))).strip()
            a = str(row.get("answer", row.get("output", row.get("response", "")))).strip()
            if q and a:
                 records.append({"question": q, "answer": a, "source": DATASET_ID})
        
        if not records:
            print("[WARN] Could not automatically map question/answer columns. Saving raw rows.")
            for row in ds:
                 records.append(dict(row) | {"source": DATASET_ID})
        else:
             print(f"[INFO] Extracted {len(records)} Q&A pairs.")

        return records

    except Exception as e:
        print(f"[ERROR] Could not load dataset: {e}")
        return None


def save_records(records: list[dict], path: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)
    print(f"[INFO] Saved {len(records)} records → '{path}'")


def main():
    records = try_download()
    if not records:
        print(
            "\n[ERROR] Download failed.\n"
            "Please ensure you are logged in:\n"
            "    huggingface-cli login\n"
            "And try again."
        )
        return

    save_records(records, OUTPUT_PATH)
    print(f"\n[DONE] Sinhala Farming data saved → {OUTPUT_PATH}")
    print("Next step: Add to merge_datasets.py and run it.")

if __name__ == "__main__":
    main()
