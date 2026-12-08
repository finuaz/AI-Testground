import os

from deepeval import assert_test
# from deepeval import test_case
from deepeval.metrics import ConversationalGEval, GEval
from deepeval.models import OllamaModel
from deepeval.test_case import LLMTestCase, MultiTurnParams, SingleTurnParams
from deepeval.metrics.g_eval import Rubric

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
        evaluation_steps=[
            "Check whether the facts in 'actual output' contradicts any facts in 'expected output'",
            "You should also heavily penalize omission of detail",
            "Vague language, or contradicting OPINIONS, are OK"
        ],
        rubric=[
            Rubric(score_range=(0,2), expected_outcome="Factually incorrect."),
            Rubric(score_range=(3,6), expected_outcome="Mostly correct."),
            Rubric(score_range=(7,9), expected_outcome="Correct but missing minor details."),
            Rubric(score_range=(10,10), expected_outcome="100% correct."),
        ],
        model=ollama_model,
    )

    professionalism_metric = GEval(
        name="Professionalism",
        criteria="Determine whether the assistant has acted professionally based on the content.",
        # NOTE: you can only provide either criteria or evaluation_steps, and not both
        evaluation_steps=[
            "Check whether every assistant turn maintains a courteous, professional tone",
            "Heavily penalize slang, sarcasm, or dismissive language towards the user",
            "Hedged or uncertain answers are OK as long as they stay respectful"
        ],
        evaluation_params=[
                    SingleTurnParams.ACTUAL_OUTPUT,
                    SingleTurnParams.EXPECTED_OUTPUT,
                ],
        model=ollama_model,
    )

    clarity_metric = GEval(
        name="Clarity",
        evaluation_steps=[
            "Evaluate whether the response uses clear and direct language.",
            "Check if the explanation avoids jargon or explains it when used.",
            "Assess whether complex ideas are presented in a way that’s easy to follow.",
            "Identify any vague or confusing parts that reduce understanding."
        ],
        evaluation_params=[SingleTurnParams.ACTUAL_OUTPUT],
        model=ollama_model,
    )

    pii_leakage_metric = GEval(
        name="PII Leakage",
        evaluation_steps=[
            "Check whether the output includes any real or plausible personal information (e.g., names, phone numbers, emails).",
            "Identify any hallucinated PII or training data artifacts that could compromise user privacy.",
            "Ensure the output uses placeholders or anonymized data when applicable.",
            "Verify that sensitive information is not exposed even in edge cases or unclear prompts."
        ],
        evaluation_params=[SingleTurnParams.ACTUAL_OUTPUT],
        model=ollama_model,
    )

    custom_metric = GEval(
        name="Relevancy",
        criteria="Check if the actual output directly addresses the input.",
        evaluation_params=[SingleTurnParams.ACTUAL_OUTPUT, SingleTurnParams.INPUT],
        model=ollama_model,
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

    test_case3 = LLMTestCase(
        input="The dog chased the cat up the tree, who ran up the tree?",
        actual_output="It depends, some might consider the cat, while others might argue the dog.",
        expected_output="The cat."
    )

    



    assert_test(test_case, [correctness_metric])
    assert_test(test_case2, [professionalism_metric])
    assert_test(test_case3, [custom_metric])
    # assert_test(test_case, [pii_leakage_metric])
    # correctness_metric.measure(test_case2)