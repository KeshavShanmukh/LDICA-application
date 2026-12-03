import pytest

from scripts.validate_project import check_questions


def _question(**updates):
    question = {
        "key": "sample",
        "choices": ["first", "second"],
        "answer": 1,
        "unit": 1,
    }
    question.update(updates)
    return question


def test_check_questions_accepts_valid_question():
    check_questions([_question()])


@pytest.mark.parametrize(
    ("updates", "message"),
    [
        ({"choices": "first,second"}, "Invalid answer index or choices"),
        ({"choices": ["first", ""]}, "Invalid answer index or choices"),
        ({"answer": True}, "Invalid answer index or choices"),
        ({"answer": 2}, "Invalid answer index or choices"),
        ({"unit": True}, "Invalid unit number"),
        ({"unit": 6}, "Invalid unit number"),
    ],
)
def test_check_questions_rejects_malformed_fields(updates, message):
    with pytest.raises(ValueError, match=message):
        check_questions([_question(**updates)])


def test_check_questions_rejects_duplicate_keys():
    with pytest.raises(ValueError, match="Duplicate question key"):
        check_questions([_question(), _question()])


@pytest.mark.parametrize("question", [None, []])
def test_check_questions_rejects_non_object_entries(question):
    with pytest.raises(ValueError, match="Question entries must be objects"):
        check_questions([question])
