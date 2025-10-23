#!/usr/bin/env python3
# 🇿🇼 AgriBrain Evidence Engine (Full File)
# This powers both the API and local agentic reasoning.
# Uses ChromaDB + Mistral (via Ollama) + Web Search for Zimbabwe agricultural documents.

import chromadb
from sentence_transformers import SentenceTransformer
import requests
import json
from pathlib import Path
import sys

# Import web search tool
sys.path.append(str(Path(__file__).parent.parent))
from backend.tools.web_search import WebSearchTool

# --------------------------
# CONFIGURATION
# --------------------------
VECTOR_STORE_DIR = Path("/Users/providencemtendereki/zim_ai_factory/vector_store")
COLLECTION_NAME = "zim_ai_knowledge"
OLLAMA_API = "http://127.0.0.1:11434/api/generate"

# --------------------------
# SETUP MODELS
# --------------------------
print("🚀 Initializing AgriBrain Evidence Engine...")
client = chromadb.PersistentClient(path=str(VECTOR_STORE_DIR))
embedder = SentenceTransformer("all-MiniLM-L6-v2")
web_search = WebSearchTool()

# --------------------------
# HELPER FUNCTIONS
# --------------------------

def ollama_generate(prompt: str, model: str = "mistral:latest", stream: bool = False) -> str:
    """Query Ollama locally and return response text."""
    payload = {
        "model": model, 
        "prompt": prompt,
        "stream": stream,
        "options": {
            "temperature": 0.3,  # More focused, faster
            "num_predict": 500,  # Limit length for speed
        }
    }
    try:
        r = requests.post(OLLAMA_API, json=payload, timeout=120, stream=stream)  # Reduced timeout
        r.raise_for_status()
        response_text = ""
        for line in r.iter_lines():
            if line:
                try:
                    j = json.loads(line)
                    if "response" in j:
                        response_text += j["response"]
                except json.JSONDecodeError:
                    continue
        return response_text.strip()
    except Exception as e:
        return f"[Error contacting Ollama] {e}"

# --------------------------
# CORE RETRIEVAL FUNCTION
# --------------------------

def retrieve_context(question: str, top_k: int = 10):
    """Search ChromaDB for the most relevant Zimbabwean documents."""
    try:
        col = client.get_collection(COLLECTION_NAME)
    except Exception as e:
        raise RuntimeError(f"ChromaDB collection load failed: {e}")

    query_emb = embedder.encode([question], normalize_embeddings=True).tolist()
    results = col.query(query_embeddings=query_emb, n_results=top_k)

    # Build structured evidence with citations
    evidence_pieces = []
    unique_sources = []
    source_map = {}  # Maps source to citation number
    
    for i, doc in enumerate(results.get("documents", [[]])[0]):
        meta = results.get("metadatas", [[]])[0][i] if results.get("metadatas") else {}
        source = meta.get("source", f"doc_{i}")
        
        # Assign citation numbers to unique sources
        if source not in source_map:
            source_map[source] = len(unique_sources) + 1
            unique_sources.append(source)
        
        citation_num = source_map[source]
        evidence_pieces.append({
            "text": doc,
            "source": source,
            "citation": citation_num
        })
    
    return evidence_pieces, unique_sources

# --------------------------
# MAIN LOGIC — QUERY RAG
# --------------------------

def query_rag(question: str):
    """
    FAST query interface for AgriBrain Evidence Engine.
    Strategy: Documents FIRST + Web supplement with clickable URLs
    1️⃣ Retrieve from local docs (< 1 sec)
    2️⃣ Supplement with 1-2 web sources (parallel)
    3️⃣ Generate answer with inline citations + URLs
    """
    import time
    import threading
    start = time.time()
    print(f"🧠 Q: {question}")

    # STEP 1: Get local evidence FAST
    evidence_pieces, doc_sources = retrieve_context(question, top_k=5)

    if not evidence_pieces:
        return (
            "No Zimbabwean agricultural data found in local documents. Try rephrasing your question.",
            []
        )

    # STEP 2: Fetch web sources in parallel (non-blocking)
    web_sources = []
    web_context = ""
    
    def fetch_web():
        nonlocal web_sources, web_context
        try:
            print("🌐 Searching web for supplementary sources...")
            search_results = web_search.search(question, max_results=3, trusted_only=True)
            for i, result in enumerate(search_results, len(evidence_pieces) + 1):
                web_sources.append({
                    'url': result['url'],
                    'title': result['title'],
                    'domain': result.get('domain', ''),
                    'snippet': result.get('snippet', ''),
                    'citation': i,
                    'type': 'web'
                })
                web_context += f"\n\n[{i}] {result['snippet'][:400]}\nSource: {result['title']} ({result['url']})"
        except Exception as e:
            print(f"⚠️ Web search failed: {e}")
    
    # Start web search in background
    web_thread = threading.Thread(target=fetch_web)
    web_thread.start()

    # STEP 3: Build context from local docs
    context_parts = []
    for piece in evidence_pieces[:5]:
        context_parts.append(f"[{piece['citation']}] {piece['text'][:600]}")
    
    context = "\n\n".join(context_parts)
    
    # Wait for web search (max 5 seconds)
    web_thread.join(timeout=5)
    
    # Add web context if available
    if web_context:
        context += web_context

    # STEP 4: Generate answer with all sources
    prompt = f"""You are Dr. AgriBrain. Answer using ONLY the evidence provided. Be direct and cite sources [1][2].

QUESTION: {question}

EVIDENCE:
{context}

Answer with:
• Key facts [cite sources]
• Specific recommendations [cite sources]
• Regional/variety details if available [cite sources]

Answer:"""
    
    answer = ollama_generate(prompt, model="mistral:latest")
    
    elapsed = time.time() - start
    print(f"⌚ Retrieved and generated in {elapsed:.2f}s")
    
    # Build structured sources - docs as strings, web as objects
    structured_sources = []
    
    # Add document sources as strings
    for doc_src in doc_sources:
        structured_sources.append({
            'type': 'document',
            'source': doc_src
        })
    
    # Add web sources as structured objects with URLs
    for ws in web_sources:
        structured_sources.append({
            'type': 'web',
            'title': ws['title'],
            'url': ws['url'],
            'domain': ws['domain']
        })
    
    print(f"📚 Total sources: {len(structured_sources)} (Docs: {len(doc_sources)}, Web: {len(web_sources)})")
    if web_sources:
        print(f"🌐 Web sources: {[ws['url'] for ws in web_sources]}")
    
    return answer, structured_sources

# --------------------------
# MANUAL TEST MODE
# --------------------------

if __name__ == "__main__":
    print("💡 AgriBrain Evidence Engine — Test Mode (Mistral + ChromaDB)")
    while True:
        q = input("\nAsk (or 'exit'): ").strip()
        if q.lower() in ("exit", "quit"):
            print("👋 Shutting down Evidence Engine.")
            break
        answer, srcs = query_rag(q)
        print("\n🧩 Final Evidence-Based Answer:\n")
        print(answer)
        print("\n📚 Sources Used:")
        for s in srcs:
            print(" •", s)
