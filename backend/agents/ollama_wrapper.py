#!/usr/bin/env python3
# =============================================================
# 🧠 OllamaCrewWrapper — CrewAI-compatible LLM
# =============================================================

from langchain_ollama import ChatOllama

class OllamaCrewWrapper:
    def __init__(self, model="mistral:latest", base_url="http://127.0.0.1:11434"):
        self.client = ChatOllama(model=model, base_url=base_url)

    def __call__(self, prompt, **kwargs):
        """Allow direct call like llm(prompt)."""
        return self.client.invoke(prompt)

    def invoke(self, prompt, **kwargs):
        """Compatibility for CrewAI."""
        return self.client.invoke(prompt)

    def predict(self, prompt, **kwargs):
        """Compatibility for LangChain-style predict."""
        return self.invoke(prompt)

    def supports_stop_words(self):
        """Required by CrewAI's executor"""
        return True

    def __repr__(self):
        return f"OllamaCrewWrapper(model={self.client.model})"
