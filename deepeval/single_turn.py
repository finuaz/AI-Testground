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

def test_correctness():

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

    test_case3 = LLMTestCase(
        input="The dog chased the cat up the tree, who ran up the tree?",
        actual_output="It depends, some might consider the cat, while others might argue the dog.",
        expected_output="The cat."
    )


    assert_test(test_case, [correctness_metric])
    assert_test(test_case2, [professionalism_metric])
    assert_test(test_case3, [clarity_metric, pii_leakage_metric, relevancy_metric])