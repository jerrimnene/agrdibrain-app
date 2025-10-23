#!/usr/bin/env python3
# 🇿🇼 AgriBrain Evidence API — connects Next.js dashboard to Evidence Engine

import sys
from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

# Allow backend.agents imports to work
sys.path.append("/Users/providencemtendereki/zim_ai_factory")

from backend.agents.coordinator_evidence import get_evidence_answer  # ✅ Use your existing logic

app = FastAPI(title="AgriBrain Evidence API", version="1.0")

# Allow frontend dashboard to access this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/query")
def query_endpoint(q: str = Query(..., description="User query")):
    try:
        result = get_evidence_answer(q)
        return {"results": [result]}
    except Exception as e:
        return {"error": str(e)}

@app.get("/")
def root():
    return {"message": "AgriBrain Evidence API running."}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
