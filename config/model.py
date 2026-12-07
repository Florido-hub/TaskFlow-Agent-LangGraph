import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_core.language_models import BaseChatModel

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

TEMPERATURA = 0.1
TIMEOUT = 600

AI_PROVIDER = os.getenv("AI_PROVIDER", "ollama").lower()

def criar_modelo() -> BaseChatModel:
    """
    Inicializa o modelo de acordo com o provider configurado
    no arquivo .env.
    """

    if AI_PROVIDER == "google":
        from langchain_google_genai import ChatGoogleGenerativeAI

        api_key = os.getenv("GOOGLE_API_KEY")
        model_name = os.getenv("GEMINI_MODEL")

        if not api_key or not model_name:
            raise ValueError(
                "Configure GOOGLE_API_KEY e GEMINI_MODEL no .env."
            )

        return ChatGoogleGenerativeAI(
            model=model_name,
            api_key=api_key,
            temperature=TEMPERATURA,
            timeout=TIMEOUT,
            max_retries=2,
        )

    if AI_PROVIDER == "ollama":
        from langchain_ollama import ChatOllama

        model_name = os.getenv("OLLAMA_MODEL")
        ollama_url = os.getenv("OLLAMA_URL")

        if not model_name or not ollama_url:
            raise ValueError(
                "Configure OLLAMA_MODEL e OLLAMA_URL no .env."
            )

        return ChatOllama(
            model=model_name,
            base_url=ollama_url,
            temperature=TEMPERATURA,
            timeout=TIMEOUT,
        )

    raise ValueError(
        f"Provider '{AI_PROVIDER}' não suportado. "
        "Utilize 'google' ou 'ollama'."
    )
