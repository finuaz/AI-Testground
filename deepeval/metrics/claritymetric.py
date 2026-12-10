from deepeval.metrics import GEval
from deepeval.test_case import SingleTurnParams
from models.ollama_model import create_ollama_model

def clarity_metric() -> GEval:
    return GEval(
        name="Clarity",
        evaluation_steps=[
            "Evaluate whether the response uses clear and direct language.",
            "Check if the explanation avoids jargon or explains it when used.",
            "Assess whether complex ideas are presented in a way that’s easy to follow.",
            "Identify any vague or confusing parts that reduce understanding."
        ],
        evaluation_params=[SingleTurnParams.ACTUAL_OUTPUT],
        model=create_ollama_model(),
        )
