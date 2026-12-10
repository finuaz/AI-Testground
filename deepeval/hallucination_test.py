import sys
from pathlib import Path

from deepeval.metrics import HallucinationMetric
from deepeval.test_case import LLMTestCase
from deepeval import evaluate
# DeepEval's pytest runner may not add this test file's directory to sys.path.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from models.ollama_model import create_ollama_model

ollama_model = create_ollama_model()

context = ["A man with blond-hair, and a brown shirt drinking out of a public water fountain."]
question = "What was the blond doing?"

prompt = f"""Answer the question using only the context below.

Context: {context[0]}
Question: {question}
Answer:"""
generated = ollama_model.generate(prompt)
actual_output = generated[0] if isinstance(generated, tuple) else generated

test_case = LLMTestCase(
    input=question,
    actual_output=actual_output,
    context=context
)
metric = HallucinationMetric(threshold=0.5, model=ollama_model)

# To run metric as a standalone
# metric.measure(test_case)
# print(metric.score, metric.reason)

evaluate(test_cases=[test_case], metrics=[metric])
print("\n=== Ollama response evaluated ===", flush=True)
print(actual_output, flush=True)
print(f"Hallucination score: {metric.score} | reason: {metric.reason}", flush=True)
