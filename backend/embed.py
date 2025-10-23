from sentence_transformers import SentenceTransformer
import chromadb, json

client = chromadb.PersistentClient(path="vector_store")
collection = client.get_or_create_collection("zim_ai_knowledge")
model = SentenceTransformer('all-MiniLM-L6-v2')

with open("data_processed/zim_texts.jsonl") as f:
    for line in f:
        doc = json.loads(line)
        emb = model.encode(doc["text"]).tolist()
        collection.add(ids=[doc["file"]], embeddings=[emb], documents=[doc["text"]])
        print(f"✅ Embedded {doc['file']}")

print("✅ Embedding complete and stored in ChromaDB.")
