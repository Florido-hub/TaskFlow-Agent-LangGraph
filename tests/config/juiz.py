import os

def obter_juiz():
    provider = os.getenv("JUIZ_PROVIDER")

    if provider == "google":
        from deepeval.models import GeminiModel  # requer: pip install google-genai

        return GeminiModel(
            model=os.getenv("GEMINI_MODEL"),
            api_key=os.getenv("GOOGLE_API_KEY")
        )

    from deepeval.models import OllamaModel  # requer: pip install ollama

    return OllamaModel(
        model=os.getenv("JUIZ_MODEL"),
        base_url=os.getenv("OLLAMA_URL", "http://localhost:11434"),
    )