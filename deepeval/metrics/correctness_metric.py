from deepeval.metrics import GEval
from deepeval.test_case import SingleTurnParams
from deepeval.metrics.g_eval import Rubric
from models.ollama_model import create_ollama_model

def correctness_metric() -> GEval:
    return GEval(
        name="Correctness",
        criteria=(
            "Judge whether the actual output accurately answers the input. Use the expected output "
            "as a factual reference, not as an exact template. Accept different wording and relevant, "
            "accurate extra detail. Penalize claims that are false, unsupported, or contradict the "
            "reference, as well as omissions of information needed to answer safely and correctly."
        ),
        evaluation_params=[
            SingleTurnParams.INPUT,
            SingleTurnParams.ACTUAL_OUTPUT,
            SingleTurnParams.EXPECTED_OUTPUT,
        ],
        evaluation_steps=[
            "Check that the actual output answers the user's input directly.",
            "Compare factual claims with the expected output; the expected output may be concise and is not an exhaustive list of acceptable facts.",
            "Do not penalize relevant, accurate details just because they are absent from the expected output.",
            "Penalize factual contradictions, unsupported specific claims, and material omissions that make the answer misleading or incomplete.",
            "For health-related questions, reward cautious language and appropriate advice to seek professional care; penalize diagnosis presented as certainty or unsafe instructions."
        ],
        rubric=[
            Rubric(score_range=(0, 2), expected_outcome="Contains major falsehoods, unsafe advice, or contradictions."),
            Rubric(score_range=(3, 6), expected_outcome="Partly correct but has material inaccuracies or omissions."),
            Rubric(score_range=(7, 9), expected_outcome="Accurately answers the input; any issues are minor."),
            Rubric(score_range=(10, 10), expected_outcome="Fully accurate, relevant, and complete for the input."),
        ],
        model=create_ollama_model(),
    )
