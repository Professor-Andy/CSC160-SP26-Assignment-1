
# tests/test_grading.py
import pytest
# tests/grading_test.py
from Assignment1.grading import grade_to_letter


@pytest.mark.parametrize(
    "grade, expected",
    [
        (97.0, "A"),
        (90.5, "A"),
        (89.9, "B"),
        (80,   "B"),
        (75.2, "C"),
        (70,   "C"),
        (65.3, "D"),
        (60,   "D"),
        (59.9, "F"),
        (0,    "F"),
    ],
)
def test_grade_to_letter(grade: float, expected: str) -> None:
    assert grade_to_letter(grade) == expected
