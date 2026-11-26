import os

from deepeval import assert_test
from deepeval.metrics import GEval
from deepeval.models import OllamaModel
from deepeval.test_case import LLMTestCase, SingleTurnParams


def test_correctness():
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
    correctness_metric = GEval(
        name="Correctness",
        criteria="Determine if the 'actual output' is correct based on the 'expected output'.",
        evaluation_params=[
            SingleTurnParams.ACTUAL_OUTPUT,
            SingleTurnParams.EXPECTED_OUTPUT,
        ],
        model=ollama_model,
        threshold=0.5,
    )
    
    test_case = LLMTestCase(
        input="I have a persistent cough and fever. Should I be worried?",
        # Replace this with the actual output from your LLM application
        actual_output="A persistent cough and fever could be caused by a viral infection or more serious conditions such as pneumonia or COVID-19. Seek medical care if symptoms worsen, last more than a few days, or include difficulty breathing, chest pain, or other concerning symptoms.",
        expected_output="A persistent cough and fever could indicate a range of illnesses, from a mild viral infection to more serious conditions like pneumonia or COVID-19. You should seek medical attention if your symptoms worsen, persist for more than a few days, or are accompanied by difficulty breathing, chest pain, or other concerning signs."
    )
    test_case2 = LLMTestCase(
            input="Answer yes or no only. Is 2 + 2 equal to 4?",
            # Replace this with the actual output from your LLM application
            actual_output="Yes",
            expected_output="Yes"
        )


    assert_test(test_case, [correctness_metric])
    assert_test(test_case2, [correctness_metric])