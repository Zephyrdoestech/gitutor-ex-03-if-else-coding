from src.evaluator import evaluate_attempt


def test_passes_on_exact_threshold():
    assert evaluate_attempt(75, 75) == "PASSED"


def test_passes_above_threshold():
    assert evaluate_attempt(92, 75) == "PASSED"


def test_retries_below_threshold():
    assert evaluate_attempt(74, 75) == "RETRY"
