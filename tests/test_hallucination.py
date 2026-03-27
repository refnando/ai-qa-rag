# tests/test_hallucination.py
from rag.pipeline import query_rag

def test_no_hallucination():
    question = "Do they offer loans in Mexico?"
    response = query_rag(question).lower()

    assert "no" in response or "only in the united states" in response