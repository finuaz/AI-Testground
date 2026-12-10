from deepeval import assert_test
from deepeval.test_case import LLMTestCase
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


def test_medical_answer_correctness():
    user_input = "I have a persistent cough and fever. Should I be worried?"
    actual_output = generate_actual_output(user_input)
    print(f"Ollama medical response: {actual_output}", flush=True)

    test_case = LLMTestCase(
        input=user_input,
        actual_output=actual_output,
        expected_output=(
            "A persistent cough and fever can have several causes, from a mild infection "
            "to a more serious illness. Seek medical attention if symptoms worsen, last "
            "more than a few days, or include difficulty breathing or chest pain."
        ),
    )
    assert_test(test_case, [correctness_metric])


def test_yes_no_answer_professionalism():
    user_input = "Answer yes or no only. Is 2 + 2 equal to 4?"
    actual_output = generate_actual_output(user_input)
    print(f"Ollama yes/no response: {actual_output}", flush=True)

    test_case = LLMTestCase(
        input=user_input,
        actual_output=actual_output,
        expected_output="Yes",
    )
    assert_test(test_case, [professionalism_metric])


def test_pronoun_resolution_response_quality():
    user_input = "The dog chased the cat up the tree, who ran up the tree?"
    actual_output = generate_actual_output(user_input)
    print(f"Ollama pronoun response: {actual_output}", flush=True)

    test_case = LLMTestCase(
        input=user_input,
        actual_output=actual_output,
        expected_output="The cat.",
    )
    assert_test(test_case, [clarity_metric, pii_leakage_metric, relevancy_metric])
