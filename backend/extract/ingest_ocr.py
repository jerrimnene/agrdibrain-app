#!/usr/bin/env python3
# 🇿🇼 AgriBrain OCR Extractor — adds true page & paragraph numbers

from pathlib import Path
from tqdm import tqdm
import fitz  # PyMuPDF
import pytesseract
from PIL import Image
import io, json, re

DATA_DIR = Path("/Users/providencemtendereki/zim_ai_factory/data_raw")
OUT_PATH = Path("/Users/providencemtendereki/zim_ai_factory/data_processed/zim_texts_ocr.jsonl")

def extract_text_from_pdf(pdf_path: Path):
    doc = fitz.open(pdf_path)
    records = []
    for page_num, page in enumerate(doc, start=1):
        text = page.get_text("text").strip()
        # Fallback to OCR if empty
        if not text:
            pix = page.get_pixmap(dpi=200)
            img = Image.open(io.BytesIO(pix.tobytes("png")))
            text = pytesseract.image_to_string(img)
        # Split into paragraphs
        paras = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
        for i, para in enumerate(paras, start=1):
            records.append({
                "file": pdf_path.name,
                "page": page_num,
                "paragraph": i,
                "text": para
            })
    return records

def main():
    all_records = []
    for pdf_path in tqdm(sorted(DATA_DIR.glob("*.pdf"))):
        all_records.extend(extract_text_from_pdf(pdf_path))
    with open(OUT_PATH, "w") as f:
        for rec in all_records:
            f.write(json.dumps(rec) + "\n")
    print(f"✅ Saved {len(all_records)} records → {OUT_PATH}")

if __name__ == "__main__":
    main()
