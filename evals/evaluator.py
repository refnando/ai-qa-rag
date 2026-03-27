# evals/evaluator.py
def evaluate_response(response, expected_keywords):
    score = 0
    for keyword in expected_keywords:
        if keyword.lower() in response.lower():
            score += 1
    return score / len(expected_keywords)