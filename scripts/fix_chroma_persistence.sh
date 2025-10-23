#!/bin/bash
echo "🔧 Applying persistent ChromaDB storage fix..."
sed -i '' 's/chromadb.Client()/chromadb.PersistentClient(path="vector_store")/g' ../backend/embed.py
sed -i '' 's/chromadb.Client()/chromadb.PersistentClient(path="vector_store")/g' ../backend/rag_engine.py
echo "✅ Done. Re-embedding required."
