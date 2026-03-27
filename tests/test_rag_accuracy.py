# tests/test_rag_accuracy.py
from rag.pipeline import query_rag

def test_correct_answer():
    question = "What is the maximum loan amount?"
    response = query_rag(question)

    assert "50,000" in response