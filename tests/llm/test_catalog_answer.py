import os

import pytest


def test_catalog_answer_is_grounded():
    if os.getenv("RUN_LLM_EVALS") != "1":
        pytest.skip("Set RUN_LLM_EVALS=1 to run live LLM evaluations")

    from deepeval import assert_test
    from deepeval.metrics import FaithfulnessMetric
    from deepeval.test_case import LLMTestCase
    from openai import OpenAI

    model = "gpt-4.1-mini"
    question = "Ile dni mam na zwrot klawiatury K42?"
    context = "Klawiaturę K42 można zwrócić w ciągu 30 dni od daty dostawy."

    with OpenAI(timeout=20.0) as client:
        response = client.responses.create(
            model=model,
            instructions="Odpowiedz po polsku wyłącznie na podstawie kontekstu.",
            input=f"Kontekst: {context}\nPytanie: {question}",
            max_output_tokens=80,
            store=False,
        )

    assert response.status == "completed"
    answer = response.output_text
    assert "30" in answer

    case = LLMTestCase(
        input=question,
        actual_output=answer,
        retrieval_context=[context],
    )

    # Dopisz utworzenie metryki i jej sprawdzenie.
    metric = FaithfulnessMetric(threshold=1.0, model=model)
