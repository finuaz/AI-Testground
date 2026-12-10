from deepeval.metrics import GEval
from deepeval.test_case import SingleTurnParams
from deepeval.metrics.g_eval import Rubric
from models.ollama_model import create_ollama_model

def professionalism_metric() -> GEval:
    return GEval(
        name="Professionalism",
                criteria="Determine whether the assistant has acted professionally based on the content.",
                
                evaluation_steps=[
                    "Check whether every assistant turn maintains a courteous, professional tone",
                    "Heavily penalize slang, sarcasm, or dismissive language towards the user",
                    "Hedged or uncertain answers are OK as long as they stay respectful"
                ],
                evaluation_params=[
                            SingleTurnParams.ACTUAL_OUTPUT,
                            SingleTurnParams.EXPECTED_OUTPUT,
                        ],
                model=create_ollama_model(),
        )
