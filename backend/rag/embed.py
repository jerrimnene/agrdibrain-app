#!/usr/bin/env python3
# =============================================================
# 🌾 AgriBrain Zimbabwe - Structured Embedding System (v2)
# =============================================================

import os, json, re
from pathlib import Path
import chromadb
from sentence_transformers import SentenceTransformer
from tqdm import tqdm
from textwrap import wrap

DATA_PROCESSED = Path("/Users/providencemtendereki/zim_ai_factory/data_processed/zim_texts.jsonl")
VECTOR_STORE_DIR = Path("/Users/providencemtendereki/zim_ai_factory/vector_store")
COLLECTION_NAME = "zim_ai_knowledge"
MODEL = "all-MiniLM-L6-v2"

# Only agricultural keywords allowed
AGRI_KEYWORDS = [
    "maize","soyabean","cabbage","tomato","tobacco","cotton","wheat","crop","harvest",
    "agriculture","fertilizer","seed","irrigation","pest","disease","farm","agronomy",
    "manure","tractor","yield","production","rainfall","region","AGRITEX","AMA","ZFU","ZFC","SEEDCO","AGRICURA"
]

client = chromadb.PersistentClient(path=str(VECTOR_STORE_DIR))
collection = client.get_or_create_collection(COLLECTION_NAME)
model = SentenceTransformer(MODEL)

def is_agriculture_text(text: str) -> bool:
    """Check if text relates to agriculture."""
    up = text.lower()
    return any(k in up for k in AGRI_KEYWORDS)

def chunk_text(text: str, file: str):
    """Split long text into smaller, meaningful segments."""
    sentences = re.split(r'(?<=[.!?]) +', text)
    chunks = []
    chunk = ""
    for sentence in sentences:
        if len(chunk) + len(sentence) < 1000:
            chunk += " " + sentence
        else:
            if is_agriculture_text(chunk):
                chunks.append(chunk.strip())
            chunk = sentence
    if chunk and is_agriculture_text(chunk):
        chunks.append(chunk.strip())
    return chunks

def embed_documents():
    with open(DATA_PROCESSED) as f:
        records = [json.loads(line) for line in f]

    print(f"📚 Preparing to embed {len(records)} documents...")
    ids, docs, metas = [], [], []
    counter = 0

    for rec in tqdm(records):
        text = rec.get("text", "")
        file = rec.get("file", "Unknown")
        if not text.strip():
            continue

        for chunk in chunk_text(text, file):
            ids.append(str(counter))
            docs.append(chunk)
            metas.append({"file": file})
            counter += 1

    print(f"🔢 Encoding {len(docs)} Zimbabwean agricultural chunks...")
    embs = model.encode(docs, normalize_embeddings=True).tolist()
    collection.add(ids=ids, embeddings=embs, documents=docs, metadatas=metas)
    print(f"✅ Embedded {len(docs)} chunks into [{COLLECTION_NAME}] in {VECTOR_STORE_DIR}")

if __name__ == "__main__":
    embed_documents()
