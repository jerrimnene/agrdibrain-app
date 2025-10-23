#!/usr/bin/env python3
"""Quick script to rebuild the vector database from PDF documents"""

from pathlib import Path
from pypdf import PdfReader
import chromadb
from sentence_transformers import SentenceTransformer
import re

# Paths
RAW_DIR = Path("/Users/providencemtendereki/zim_ai_factory/data_raw")
VECTOR_STORE = Path("/Users/providencemtendereki/zim_ai_factory/vector_store")

print("🚀 Rebuilding AgriBrain Evidence Database...")

# Initialize
client = chromadb.PersistentClient(path=str(VECTOR_STORE))
collection = client.get_or_create_collection("zim_ai_knowledge")
model = SentenceTransformer('all-MiniLM-L6-v2')

def chunk_text(text, chunk_size=500):
    """Split text into chunks for better retrieval"""
    words = text.split()
    chunks = []
    for i in range(0, len(words), chunk_size):
        chunk = " ".join(words[i:i+chunk_size])
        if chunk.strip():
            chunks.append(chunk)
    return chunks

# Process PDFs
pdf_files = list(RAW_DIR.glob("*.pdf"))
print(f"📄 Found {len(pdf_files)} PDF files")

doc_count = 0
for pdf_file in pdf_files:
    try:
        print(f"📖 Processing: {pdf_file.name}")
        reader = PdfReader(pdf_file)
        text = " ".join([page.extract_text() for page in reader.pages if page.extract_text()])
        
        # Clean text
        text = re.sub(r'\s+', ' ', text).strip()
        
        if not text:
            print(f"  ⚠️  Empty document, skipping")
            continue
        
        # Split into chunks
        chunks = chunk_text(text, chunk_size=500)
        print(f"  📦 Split into {len(chunks)} chunks")
        
        # Embed and store each chunk
        for i, chunk in enumerate(chunks):
            chunk_id = f"{pdf_file.stem}_chunk_{i}"
            embedding = model.encode(chunk, normalize_embeddings=True).tolist()
            
            collection.add(
                ids=[chunk_id],
                embeddings=[embedding],
                documents=[chunk],
                metadatas=[{"source": pdf_file.name, "chunk": i}]
            )
            doc_count += 1
        
        print(f"  ✅ Embedded {len(chunks)} chunks from {pdf_file.name}")
    
    except Exception as e:
        print(f"  ❌ Error processing {pdf_file.name}: {e}")

print(f"\n✅ Database rebuilt successfully!")
print(f"📊 Total documents in collection: {collection.count()}")
print(f"🎯 Ready to answer evidence-backed questions!")
