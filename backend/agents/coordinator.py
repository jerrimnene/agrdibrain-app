#!/usr/bin/env python3
# 🌾 AgriBrain Multi-Agent Reasoner (Evidence-Backed Edition)
import sys, os, json
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

import chromadb
from langchain_ollama import ChatOllama

# ---- ChromaDB connection ----
VECTOR_PATH = "/Users/providencemtendereki/zim_ai_factory/vector_store"
client = chromadb.PersistentClient(path=VECTOR_PATH)
collection = client.get_collection("zim_ai_knowledge")

# ---- Ollama LLM ----
ollama = ChatOllama(model="mistral:latest",
                    base_url="http://127.0.0.1:11434",
                    temperature=0.25)

# ---- Retrieve text + metadata ----
def query_rag(question: str, n_results=5):
    res = collection.query(query_texts=[question], n_results=n_results)
    docs = res.get("documents", [[]])[0]
    metas = res.get("metadatas", [[]])[0]
    pairs = []
    for d, m in zip(docs, metas):
        fname = m.get("source", m.get("file", "Unknown"))
        page = m.get("page", "?")
        pairs.append({"file": fname, "page": page, "text": d[:500]})
    return pairs

# ---- Expert agents ----
def call_agent(role, backstory, question, context):
    context_text = "\n\n".join(
        [f"[{c['file']} p{c['page']}] → {c['text']}" for c in context])
    prompt = f"""
You are {role}.
Backstory: {backstory}

Question: {question}

Context from Zimbabwean agricultural documents:
{context_text}

Give a structured factual answer (Observation, Inference, Recommendation, Evidence).
"""
    return ollama.invoke(prompt).content

def agent_pipeline(question: str):
    print(f"\n🌍  Multi-Agent Reasoning on: {question}\n")
    context = query_rag(question)

    agr = call_agent("Senior AGRITEX Agronomist",
                     "Analyses yields, soils, and seed varieties for Zimbabwe.",
                     question, context)
    eco = call_agent("Agricultural Economist",
                     "Evaluates profitability and market implications for Zimbabwean crops.",
                     question, context)
    clim = call_agent("Agro-Climatologist",
                      "Assesses rainfall, temperature and regional risks.",
                      question, context)

    evidence_list = "\n".join([f"• {c['file']} (p{c['page']})" for c in context])

    synthesis_prompt = f"""
You are Dr AgriBrain Zimbabwe.
Combine the three expert views below into one concise integrated answer with:
Observation · Inference · Recommendation · Evidence · Sources.

Agronomist:\n{agr}\n
Economist:\n{eco}\n
Climatologist:\n{clim}\n

Limit evidence strictly to these source files:
{evidence_list}
"""
    result = ollama.invoke(synthesis_prompt).content
    print("\n🧩 Final Integrated Answer (Dr AgriBrain Synthesis):\n")
    print(result)

    print("\n📚 Sources Used:")
    for c in context:
        print(f"   • {c['file']} (p{c['page']})")
    return result

if __name__ == "__main__":
    print("💡 AgriBrain Evidence-Backed Reasoner Online")
    while True:
        q = input("\nAsk (or 'exit'): ").strip()
        if q.lower() in ("exit", "quit"):
            print("👋 Good-bye from Dr AgriBrain Zimbabwe!")
            break
        agent_pipeline(q)
