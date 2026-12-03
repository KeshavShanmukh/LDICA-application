import pytest

from scripts.validate_project import check_question


@pytest.mark.parametrize(
    ("field", "value", "message"),
    [
        ("answer", True, "Invalid answer index"),
        ("unit", True, "Invalid unit number"),
    ],
)
def test_question_validation_rejects_boolean_integers(field, value, message):
    question = {"key": "sample", "choices": ["a", "b"], "answer": 0, "unit": 1}
    question[field] = value

    with pytest.raises(ValueError, match=message):
        check_question(question)


def test_question_validation_accepts_valid_integer_fields():
    check_question({"key": "sample", "choices": ["a", "b"], "answer": 1, "unit": 5})
