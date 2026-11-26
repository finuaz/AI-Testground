import os

from deepeval import assert_test
from deepeval.test_case import Turn, ConversationalTestCase
from deepeval.metrics import ConversationalGEval
from deepeval.models import OllamaModel

def test_professionalism():
    ollama_api_key = os.getenv("OLLAMA_API_KEY")
    client_options = (
        {"headers": {"Authorization": f"Bearer {ollama_api_key}"}}
        if ollama_api_key
        else {}
    )
    ollama_model = OllamaModel(
        model=os.getenv("OLLAMA_MODEL", "gemma3:1b"),
        base_url=os.getenv("OLLAMA_URL", "http://localhost:11434"),
        **client_options,
    )
    professionalism_metric = ConversationalGEval(
        name="Professionalism",
        criteria="Determine whether the assistant has acted professionally based on the content.",
        threshold=0.5
    )
    test_case = ConversationalTestCase(
        turns=[
            Turn(role="user", content="What is DeepEval?"),
            Turn(role="assistant", content="DeepEval is an open-source LLM eval package.")
        ]
    )
    assert_test(test_case, [professionalism_metric])