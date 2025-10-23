#!/usr/bin/env python3
# 🇿🇼 AgriBrain Evidence Engine (function-based for API)

import datetime
from backend.rag_engine import query_rag  # ✅ corrected import path

def get_evidence_answer(question: str):
    """
    Core function used by API and CLI.
    Takes a question, runs retrieval + reasoning, and returns structured result.
    Sources are returned as structured objects with type, title, URL for web sources.
    """
    try:
        answer, sources = query_rag(question)
        
        # Format sources - keep structure for web sources, format docs as strings
        formatted_sources = []
        for i, source in enumerate(sources, 1):
            if isinstance(source, dict) and source.get('type') == 'web':
                # Web source with clickable URL
                formatted_sources.append({
                    "number": i,
                    "type": "web",
                    "title": source.get('title', 'Web Source'),
                    "url": source.get('url', ''),
                    "domain": source.get('domain', '')
                })
            elif isinstance(source, dict) and source.get('type') == 'document':
                # Document source
                formatted_sources.append({
                    "number": i,
                    "type": "document",
                    "document": source.get('source', str(source))
                })
            else:
                # Fallback for legacy format
                formatted_sources.append({
                    "number": i,
                    "type": "document",
                    "document": str(source)
                })
        
        # Don't append references to answer text - let frontend handle display
        result = {
            "timestamp": datetime.datetime.now().isoformat(),
            "question": question,
            "answer": answer,
            "sources": formatted_sources,  # Now returns structured list
        }
        return result

    except Exception as e:
        return {
            "timestamp": datetime.datetime.now().isoformat(),
            "question": question,
            "error": str(e),
            "sources": []
        }

if __name__ == "__main__":
    print("💡 AgriBrain Evidence Engine — Test Mode")
    while True:
        q = input("Ask (or 'exit'): ").strip()
        if q.lower() in ("exit", "quit"):
            break
        res = get_evidence_answer(q)
        print("\n🧩", res["answer"])
        print("📚 Sources:", res["sources"])
