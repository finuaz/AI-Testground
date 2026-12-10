from deepeval.metrics import GEval
from deepeval.test_case import SingleTurnParams
from models.ollama_model import create_ollama_model

def relevancy_metric() -> GEval:
    return GEval(
        name="Relevancy",
        criteria="Check if the actual output directly addresses the input.",
        evaluation_params=[SingleTurnParams.ACTUAL_OUTPUT, SingleTurnParams.INPUT],
        model=create_ollama_model(),
        )
