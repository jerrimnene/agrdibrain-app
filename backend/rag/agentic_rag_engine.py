#!/usr/bin/env python3
# =============================================================
# 🌾 AgriBrain Zimbabwe — Agentic RAG Engine (v3 Truth Mode)
# Author: Providence Mtendereki & GPT-5
# =============================================================

import os, warnings, json, subprocess
from pathlib import Path
import chromadb
from sentence_transformers import SentenceTransformer

# ---- Silence all noisy logs ----
os.environ["TOKENIZERS_PARALLELISM"] = "false"
warnings.filterwarnings("ignore")

# === CONFIGURATION ===
DATA_PROCESSED = Path("/Users/providencemtendereki/zim_ai_factory/data_processed/zim_texts.jsonl")
VECTOR_STORE_DIR = Path("/Users/providencemtendereki/zim_ai_factory/vector_store")
COLLECTION_NAME = "zim_ai_knowledge"
EMBED_MODEL = "all-MiniLM-L6-v2"
OLLAMA_MODEL = "mistral"
FACT_FILE = Path("/Users/providencemtendereki/zim_ai_factory/backend/rag/zimbabwe_facts.json")

# === Modes ===
TRUTH_MODE = True  # strict anti-hallucination mode

# === Zimbabwe relevance filter ===
ZIM_ONLY = [
    "ZIMBABWE","AGRITEX","AMA","GMB","ZFU","ZCFU","ZIMTRADE","SEED CO",
    "ZFC","WINDMILL","AGRICURA","HARARE","BULAWAYO","MASVINGO","MATABELELAND",
    "MASHONALAND","MIDLANDS","MANICALAND","ZWL","RTGS"
]

# === Load verified Zimbabwe facts ===
if FACT_FILE.exists():
    with open(FACT_FILE) as f:
        VERIFIED_FACTS = json.load(f)
else:
    VERIFIED_FACTS = {}

# === Initialize Chroma and embedder ===
client = chromadb.PersistentClient(path=str(VECTOR_STORE_DIR))
collection = client.get_collection(COLLECTION_NAME)
embedder = SentenceTransformer(EMBED_MODEL)

# === Utility ===
def run_ollama(model, prompt):
    """Run Ollama locally and capture clean output."""
    process = subprocess.Popen(
        ["ollama", "run", model],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
        text=True,
    )
    out, _ = process.communicate(prompt)
    return out.strip()

def is_zim_text(txt: str) -> bool:
    up = txt.upper()
    return any(k in up for k in ZIM_ONLY)

conversation_memory = []

# =============================================================
# MAIN REASONING ENGINE
# =============================================================
def agentic_reason(question: str):
    print(f"\n🌾 AGENTIC AGRONOMIST MODE: {question}\n")

    # ---- Retrieve relevant docs ----
    q_emb = embedder.encode(question).tolist()
    res = collection.query(query_embeddings=[q_emb], n_results=6)
    docs, metas = res["documents"][0], res["metadatas"][0]

    # ---- Keep only Zimbabwean content ----
    context_blocks = []
    for i, (d, m) in enumerate(zip(docs, metas)):
        if not is_zim_text(d): continue
        context_blocks.append(
            f"[{i+1}] {m.get('file','?')} ({m.get('publisher','?')}, {m.get('year','?')}):\n{d[:1200]}"
        )

    # ---- Truth mode: refuse hallucination ----
    if TRUTH_MODE and not context_blocks:
        print("⚠️ No verified Zimbabwean data found for this question.\n")
        print("💬 A: No verified Zimbabwean data was found in the AgriBrain corpus for this topic.\n")
        return

    # ---- Combine memory ----
    prev_turns = "\n\n".join(
        [f"Q: {t['q']}\nA: {t['a']}" for t in conversation_memory[-3:]]
    )
    memory_context = f"\n\nPrevious Discussion:\n{prev_turns}\n" if prev_turns else ""
    context = "\n\n".join(context_blocks)

    # ---- Verified factual data ----
    verified_data = "\n".join([f"- {k.replace('_',' ')}: {v}" for k,v in VERIFIED_FACTS.items()])
    fact_section = f"\nYou have verified Zimbabwean agronomic data:\n{verified_data}\nUse these only if relevant."

    # ---- Build reasoning prompt ----
    prompt = f"""
You are **AgriBrain Zimbabwe**, an expert agronomist and agricultural policy analyst.
Use ONLY verified Zimbabwean information from the context, memory, and factual dataset.
If the data is missing, clearly respond:
'No verified Zimbabwean data was found for this question in the AgriBrain corpus.'

Follow this structure:
**Observation:** ...
**Inference:** ...
**Recommendation:** ...
**Evidence:** ...

{fact_section}
{memory_context}
Context:
{context}

Question:
{question}

Answer:
"""
    answer = run_ollama(OLLAMA_MODEL, prompt)
    conversation_memory.append({"q": question, "a": answer})

    # ---- Self-Critique ----
    critique_prompt = f"""
You are AgriBrain's internal auditor.
Rate the following answer for:
1. Factual accuracy (1-10)
2. Zimbabwe relevance (1-10)
3. Data completeness (1-10)
Then write a short 3-sentence verdict.

Answer:
{answer}

Context summary:
{context[:900]}

Return JSON:
{{
 "accuracy": <1-10>,
 "relevance": <1-10>,
 "completeness": <1-10>,
 "verdict": "<summary>"
}}
"""
    critique = run_ollama(OLLAMA_MODEL, critique_prompt)

    # ---- Display ----
    print("🧠 Final Reasoned Response:\n")
    print(answer)
    print("\n📚 Sources:")
    for m in metas:
        print(f"   • {m.get('file')} | 🏛️ {m.get('publisher')} | 📅 {m.get('year')}")

    print("\n🔍 Self-Evaluation:")
    print(critique)
    print(f"\n💾 Memory now has {len(conversation_memory)} turn(s).")

# =============================================================
# CLI LOOP
# =============================================================
if __name__ == "__main__":
    print("💡 AgriBrain Agentic RAG (Truth Mode + Self-Critique) Started.")
    while True:
        try:
            q = input("\nAsk (or type 'exit'): ").strip()
            if q.lower() in ["exit", "quit"]:
                print("🫡 Session ended.")
                break
            agentic_reason(q)
        except KeyboardInterrupt:
            print("\n🫡 Session ended.")
            break
