# tests/test_reasoning.py
from rag.pipeline import query_rag

def test_reasoning():
    question = "Can someone outside the US get a loan?"
    response = query_rag(question)

    assert "no" in response.lower() or "only in the United States" in response