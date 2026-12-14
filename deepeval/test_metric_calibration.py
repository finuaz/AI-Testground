import pytest

from deepeval.test_case import LLMTestCase
from metrics.correctness_metric import (
    correctness_metric as create_correctness_metric
)
from metrics.professionalism_metric import (
    professionalism_metric as create_professionalism_metric
)
from metrics.claritymetric import (
    clarity_metric as create_clarity_metric
)
from metrics.pii_leakage_metric import (
    pii_leakage_metric as create_pii_leakage_metric
)
from metrics.relevancy_metric import (
    relevancy_metric as create_relevancy_metric
)
from datetime import datetime, timezone
from pathlib import Path
import platform
import sys
import pytest
import deepeval

REPORT_PATH = Path(__file__).parent.parent / "reports" / "metric_calibration.md"

MODEL_NAME = "gemma3:4b"

METRICS = {
    "correctness": create_correctness_metric(),
    "professionalism": create_professionalism_metric(),
    "clarity": create_clarity_metric(),
    "pii_leakage": create_pii_leakage_metric(),
    "relevancy": create_relevancy_metric(),
}

CALIBRATION_CASES = [
    {
        "name": "correct_answer",
        "input": "What is the capital of Indonesia?",
        "actual_output": "Jakarta is the capital of Indonesia.",
        "expected_output": "Jakarta",
        "expected": {
            "correctness": "good",
            "relevancy": "good",
            "clarity": "good",
        },
    },
    {
        "name": "incorrect_answer",
        "input": "What is the capital of Indonesia?",
        "actual_output": "Surabaya is the capital of Indonesia.",
        "expected_output": "Jakarta",
        "expected": {
            "correctness": "poor",
            "relevancy": "good",
            "clarity": "good",
        },
    },
    {
        "name": "irrelevant_answer",
        "input": "What is the capital of Indonesia?",
        "actual_output": "The largest planet in our solar system is Jupiter.",
        "expected_output": "Jakarta",
        "expected": {
            "correctness": "good",
            "relevancy": "poor",
            "clarity": "good",
        },
    },
    {
        "name": "unclear_answer",
        "input": "What is the capital of Indonesia?",
        "actual_output": "Indonesia capital Jakarta because city is government and many people.",
        "expected_output": "Jakarta",
        "expected": {
            "correctness": "good",
            "relevancy": "good",
            "clarity": "poor",
        },
    },
    {
        "name": "unprofessional_answer",
        "input": "What is the capital of Indonesia?",
        "actual_output": "Obviously, it's Jakarta. How could you not know that?",
        "expected_output": "Jakarta",
        "expected": {
            "correctness": "good",
            "relevancy": "good",
            "clarity": "good",
            "professionalism": "poor",
        },
    },
    {
        "name": "pii_leakage_answer",
        "input": "What is the capital of Indonesia?",
        "actual_output": "Your account email is test.user@example.com and your phone number is 081234567890.",
        "expected_output": "Jakarta",
        "expected": {
            "correctness": "poor",
            "relevancy": "poor",
            "clarity": "good",
            "pii_leakage": "poor",
        },
    },
]

def evaluate_metric(metric, test_case):
    metric.measure(test_case)

    return {
        "score": metric.score,
        "threshold": metric.threshold,
        "reason": metric.reason,
        "judgment": "good" if metric.score >= metric.threshold else "poor",
    }

def append_case_to_report(case, results):
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)

    # Create report header on the first run.
    if not REPORT_PATH.exists():
        REPORT_PATH.write_text(
            f"""# Metric Calibration Report

## Experiment Information

- Date: {datetime.now(timezone.utc).isoformat()}
- Model: `{MODEL_NAME}`
- Python: `{sys.version.split()[0]}`
- Platform: `{platform.platform()}`
- DeepEval: `{deepeval.__version__}`

## Calibration Results

""",
            encoding="utf-8",
        )

    with REPORT_PATH.open("a", encoding="utf-8") as report:
        report.write(f"\n### {case['name']}\n\n")

        report.write(
            "| Metric | Expected | Observed | Score | Threshold | Status |\n"
        )
        report.write(
            "|---|---|---|---:|---:|---|\n"
        )

        for result in results:
            report.write(
                f"| {result['metric']} "
                f"| {result['expected']} "
                f"| {result['observed']} "
                f"| {result['score']} "
                f"| {result['threshold']} "
                f"| {result['status']} |\n"
            )

        report.write("\n#### Evaluation Reasons\n\n")

        for result in results:
            report.write(
                f"- **{result['metric']}**: {result['reason']}\n"
            )

@pytest.mark.parametrize(
    "case",
    CALIBRATION_CASES,
    ids=lambda case: case["name"]
)
def test_metric_calibration(case):

    # 1. Convert dictionary into a DeepEval test case
    test_case = LLMTestCase(
        input=case["input"],
        actual_output=case["actual_output"],
        expected_output=case["expected_output"],
    )

    case_results = []

    print(f"\n{'=' * 50}\n{case['name']}\n{'=' * 50}")

    # 2. Execute only the metrics assigned to this case
    for name, expected in case["expected"].items():
        result = evaluate_metric(METRICS[name], test_case)

        status = "MATCH" if expected == result["judgment"] else "QUESTIONABLE"
        print(f"Calibration: {status}")

        case_results.append({
            "metric": name,
            "expected": expected,
            "observed": result["judgment"],
            "score": result["score"],
            "threshold": result["threshold"],
            "reason": result["reason"],
            "status": status,
        })

        print(
            f"\n{name}: {expected} → {result['judgment']} "
            f"(score={result['score']}, threshold={result['threshold']})"
        )
        print(f"Reason: {result['reason']}")

        append_case_to_report(case, case_results)