#!/usr/bin/env python3
# 🇿🇼 AgriBrain PDF Extractor — Page + Paragraph Tracking Enabled

import os
import json
from pathlib import Path
import fitz  # PyMuPDF
from tqdm import tqdm

# --- Paths ---
DATA_RAW = Path("/Users/providencemtendereki/zim_ai_factory/data_raw")
DATA_PROCESSED = Path("/Users/providencemtendereki/zim_ai_factory/data_processed/zim_texts.jsonl")
DATA_PROCESSED.parent.mkdir(parents=True, exist_ok=True)

def clean_text(text: str):
    """Basic text cleaner."""
    text = text.replace("\xa0", " ").replace("\n", " ").strip()
    while "  " in text:
        text = text.replace("  ", " ")
    return text

def extract_paragraphs_from_page(page):
    """Extract paragraphs by splitting text blocks."""
    text_blocks = page.get_text("blocks")
    paragraphs = []
    for block in text_blocks:
        txt = clean_text(block[4])
        if len(txt) > 30:  # ignore short lines
            paragraphs.append(txt)
    return paragraphs

def process_pdf(pdf_path: Path):
    """Extract page + paragraph + metadata for each PDF."""
    docs = []
    try:
        doc = fitz.open(pdf_path)
    except Exception as e:
        print(f"⚠️ Skipping {pdf_path.name} — could not open: {e}")
        return docs

    for page_num, page in enumerate(doc, start=1):
        paragraphs = extract_paragraphs_from_page(page)
        for para_num, paragraph in enumerate(paragraphs, start=1):
            record = {
                "text": paragraph,
                "meta": {
                    "file": pdf_path.name,
                    "page": page_num,
                    "paragraph": para_num,
                    "publisher": "Unknown Publisher",
                    "country": "Zimbabwe (assumed)",  # filtered later for relevance
                },
            }
            docs.append(record)
    doc.close()
    return docs

def is_relevant_to_zimbabwe(text):
    """Filter out non-Zimbabwe documents automatically."""
    z_keywords = [
        "Zimbabwe", "Harare", "AGRITEX", "Mashonaland", "Matabeleland", "Manicaland",
        "Midlands", "Masvingo", "Bulawayo", "Zim", "SeedCo", "Maguires", "GMB",
        "Chinhoyi", "Mutare", "Chiredzi", "Karoi", "Nkayi"
    ]
    text_lower = text.lower()
    return any(k.lower() in text_lower for k in z_keywords)

def main():
    all_records = []
    pdf_files = sorted([f for f in DATA_RAW.glob("*.pdf")])

    print(f"📚 Preparing to extract {len(pdf_files)} PDFs from {DATA_RAW}")
    for pdf_path in tqdm(pdf_files, desc="Extracting PDFs"):
        records = process_pdf(pdf_path)
        z_docs = [r for r in records if is_relevant_to_zimbabwe(r["text"])]
        if not z_docs:
            print(f"🚫 Skipping {pdf_path.name} (non-Zimbabwean)")
            continue
        all_records.extend(z_docs)
        print(f"✅ {pdf_path.name}: {len(z_docs)} Zimbabwe paragraphs saved")

    print(f"\n💾 Writing {len(all_records)} records to {DATA_PROCESSED}")
    with open(DATA_PROCESSED, "w") as f:
        for rec in all_records:
            f.write(json.dumps(rec) + "\n")

    print(f"✅ Saved {len(all_records)} paragraphs → {DATA_PROCESSED}")

if __name__ == "__main__":
    main()
