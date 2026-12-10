import os

from deepeval import assert_test
# from deepeval import test_case
from deepeval.metrics import ConversationalGEval, GEval
from deepeval.models import OllamaModel
from deepeval.test_case import LLMTestCase, MultiTurnParams, SingleTurnParams
from deepeval.metrics.g_eval import Rubric
from models.ollama_model import create_ollama_model
from metrics.correctness_metric import correctness_metric
from metrics.professionalism_metric import professionalism_metric
from metrics.claritymetric import clarity_metric
from metrics.pii_leakage_metric import pii_leakage_metric
from metrics.relevancy_metric import relevancy_metric

ollama_model = create_ollama_model()
correctness_metric = correctness_metric()
professionalism_metric = professionalism_metric()
clarity_metric = clarity_metric()
pii_leakage_metric = pii_leakage_metric()
relevancy_metric = relevancy_metric()


def generate_actual_output(prompt: str) -> str:
    """Run the input through Ollama and return the generated text."""
    generated = ollama_model.generate(prompt)
    return generated[0] if isinstance(generated, tuple) else generated


def test_correctness():
    input1 = "I have a persistent cough and fever. Should I be worried?"
    input2 = "Answer yes or no only. Is 2 + 2 equal to 4?"
    input3 = "The dog chased the cat up the tree, who ran up the tree?"

    actual_output1 = generate_actual_output(input1)
    actual_output2 = generate_actual_output(input2)
    actual_output3 = generate_actual_output(input3)
    print(f"Ollama output 1: {actual_output1}", flush=True)
    print(f"Ollama output 2: {actual_output2}", flush=True)
    print(f"Ollama output 3: {actual_output3}", flush=True)

    test_case = LLMTestCase(
        input=input1,
        actual_output=actual_output1,
        expected_output="A persistent cough and fever could indicate a range of illnesses, from a mild viral infection to more serious conditions like pneumonia or COVID-19. You should seek medical attention if your symptoms worsen, persist for more than a few days, or are accompanied by difficulty breathing, chest pain, or other concerning signs."
    )
    test_case2 = LLMTestCase(
            input=input2,
            actual_output=actual_output2,
            expected_output="Yes"
        )

    test_case3 = LLMTestCase(
        input=input3,
        actual_output=actual_output3,
        expected_output="The cat."
    )


    assert_test(test_case, [correctness_metric])
    assert_test(test_case2, [professionalism_metric])
    assert_test(test_case3, [clarity_metric, pii_leakage_metric, relevancy_metric])
