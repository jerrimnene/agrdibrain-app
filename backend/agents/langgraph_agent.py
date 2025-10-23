from langgraph import StateGraph, step
from backend.rag_engine import query_rag

@step()
def retrieve(context):
    q = context["question"]
    return {"context": query_rag(q)}

@step()
def generate(context):
    ctx = context["context"]
    return {"answer": f"Using local Zimbabwe context: {ctx}"}

graph = StateGraph()
graph.add(retrieve).add(generate)
agent = graph.compile()

if __name__ == "__main__":
    q = input("🧠 Question: ")
    result = agent({"question": q})
    print(result["answer"])
