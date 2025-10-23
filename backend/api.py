from fastapi import FastAPI
from backend.rag_engine import query_rag

app = FastAPI()

@app.get("/ask")
def ask(question: str):
    return {"response": query_rag(question)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
