"""Shared Ollama model configuration for DeepEval examples and tests."""

import os

from deepeval.models import OllamaModel


def create_ollama_model() -> OllamaModel:
    """Create an Ollama model using the standard environment variables.

    Reads ``OLLAMA_MODEL`` (default ``gemma3:1b``), ``OLLAMA_URL``
    (default ``http://localhost:11434``), and the optional ``OLLAMA_API_KEY``.
    """
    api_key = os.getenv("OLLAMA_API_KEY")
    client_options = (
        {"headers": {"Authorization": f"Bearer {api_key}"}} if api_key else {}
    )

    return OllamaModel(
        model=os.getenv("OLLAMA_MODEL", "gemma3:1b"),
        base_url=os.getenv("OLLAMA_URL", "http://localhost:11434"),
        **client_options,
    )
