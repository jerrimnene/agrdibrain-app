from langchain_ollama import ChatOllama

class OllamaCrewAdapter:
    """Wrapper so CrewAI can use LangChain Ollama as its LLM."""
    def __init__(self, model="mistral:latest", base_url="http://127.0.0.1:11434", temperature=0.2):
        self.model_name = model
        self.llm = ChatOllama(model=model, base_url=base_url, temperature=temperature)

    def __call__(self, prompt):
        """CrewAI calls LLM like a function, so we proxy to LangChain's invoke."""
        return self.llm.invoke(prompt).content

    def supports_stop_words(self):
        """CrewAI checks this internally — return False to skip stopword logic."""
        return False
