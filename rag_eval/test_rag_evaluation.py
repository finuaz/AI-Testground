from deepeval import assert_test

from deepeval.metrics import (
    FaithfulnessMetric,
    AnswerRelevancyMetric
)

from deepeval.test_case import LLMTestCase

from rag_eval.pipeline import RAGPipeline


rag = RAGPipeline()


def test_rag_answer_relevancy():

    result = rag.query(
        "What is retrieval augmented generation?"
    )

    test_case = LLMTestCase(
        input=result["question"],
        actual_output=result["answer"],
        retrieval_context=result["retrieved_contexts"]
    )

    metric = AnswerRelevancyMetric(
        threshold=0.7,
        include_reason=True
    )

    assert_test(
        test_case,
        [metric]
    )


def test_rag_faithfulness():

    result = rag.query(
        "What is retrieval augmented generation?"
    )

    test_case = LLMTestCase(
        input=result["question"],
        actual_output=result["answer"],
        retrieval_context=result["retrieved_contexts"]
    )

    metric = FaithfulnessMetric(
        threshold=0.7,
        include_reason=True
    )

    assert_test(
        test_case,
        [metric]
    )