from deepeval.metrics import GEval
from deepeval.test_case import SingleTurnParams
from deepeval.metrics.g_eval import Rubric
from models.ollama_model import create_ollama_model

def correctness_metric() -> GEval:
    return GEval(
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
            Rubric(score_range=(0, 2), expected_outcome="Factually incorrect."),
            Rubric(score_range=(3, 6), expected_outcome="Mostly correct."),
            Rubric(score_range=(7, 9), expected_outcome="Correct but missing minor details."),
            Rubric(score_range=(10, 10), expected_outcome="100% correct."),
        ],
        model=create_ollama_model(),
    )
