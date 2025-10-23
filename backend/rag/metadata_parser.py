#!/usr/bin/env python3
# =============================================================
# 🌾 AgriBrain Metadata Intelligence Layer
# =============================================================

import re, os, json
from pathlib import Path

RAW_DIR = Path("/Users/providencemtendereki/zim_ai_factory/data_raw")
OUTPUT_FILE = Path("/Users/providencemtendereki/zim_ai_factory/data_processed/zim_metadata.jsonl")

def parse_metadata(filename):
    # Extract metadata from structured filenames
    name = filename.replace(".pdf", "").replace(".docx", "")
    parts = re.split(r'[-_]', name)
    metadata = {
        "file": filename,
        "publisher": None,
        "year": None,
        "crop": None
    }

    # Detect publisher
    for pub in ["AGRICURA", "SEEDCO", "AGRITEX", "ZFC", "AMA", "ZFU", "MAGUIRES"]:
        if pub.lower() in name.lower():
            metadata["publisher"] = pub.capitalize()

    # Detect year
    year_match = re.search(r"(19|20)\d{2}", filename)
    if year_match:
        metadata["year"] = year_match.group(0)

    # Detect crop
    crops = ["maize", "soya", "tobacco", "cabbage", "carrot", "onion", "potato", "butternut"]
    for crop in crops:
        if crop in name.lower():
            metadata["crop"] = crop.capitalize()

    return metadata

def main():
    with open(OUTPUT_FILE, "w") as out:
        for file in os.listdir(RAW_DIR):
            if file.endswith((".pdf", ".docx")):
                meta = parse_metadata(file)
                out.write(json.dumps(meta) + "\n")
    print(f"✅ Saved metadata to {OUTPUT_FILE}")

if __name__ == "__main__":
    main()
