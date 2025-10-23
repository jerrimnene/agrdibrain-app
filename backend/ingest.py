from pathlib import Path
from pypdf import PdfReader
import docx, json

RAW_DIR = Path("/Users/providencemtendereki/Desktop/data_raw")
OUT_FILE = Path("data_processed/zim_texts.jsonl")

def extract_text(file_path):
    if file_path.suffix.lower() == ".pdf":
        try:
            return " ".join([page.extract_text() for page in PdfReader(file_path).pages if page.extract_text()])
        except Exception as e:
            print(f"Error reading {file_path}: {e}")
            return ""
    elif file_path.suffix.lower() == ".docx":
        doc = docx.Document(file_path)
        return " ".join([p.text for p in doc.paragraphs])
    elif file_path.suffix.lower() == ".txt":
        return file_path.read_text(errors="ignore")
    else:
        return ""

def main():
    records = []
    for f in RAW_DIR.glob("**/*"):
        if f.suffix.lower() in [".pdf", ".docx", ".txt"]:
            text = extract_text(f)
            if text.strip():
                records.append({"file": f.name, "text": text})
                print(f"✅ Extracted {f.name}")
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT_FILE, "w") as f:
        for r in records:
            f.write(json.dumps(r) + "\n")
    print(f"✅ Saved {len(records)} documents to {OUT_FILE}")

if __name__ == "__main__":
    main()
