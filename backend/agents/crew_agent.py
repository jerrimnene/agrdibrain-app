from crewai import Agent, Task
from backend.rag_engine import query_rag

analyst = Agent(name="ZimAnalyst", goal="Analyze Zimbabwe agri data via RAG.")
reporter = Agent(name="Reporter", goal="Write summaries for schools and ministries.")

def run_crew(query):
    data = query_rag(query)
    Task(analyst, f"Analyze this data: {data}").execute()
    Task(reporter, f"Summarize the analysis for public release.").execute()

if __name__ == "__main__":
    run_crew("Summarize maize yield differences per region.")
