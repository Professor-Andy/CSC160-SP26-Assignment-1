
import pytest
from Assignment1.word_counter import word_count

@pytest.mark.parametrize(
    "text,expected",
    [
        ("Hello world", 2),
        ("one   two     three", 3),
        ("   leading and trailing   ", 4),
        ("first line\nsecond\tthird", 3),
        ("Hello, world! How are you?", 5),
        ("", 0),
        ("a", 1),
        ("1234 !@#$", 2),
        ("C3PO, R2D2; 7-Eleven", 3),
        ("   The quick brown    fox jumps over the lazy dog  \n and then runs away!   ",12),
    ],
)
def test_word_count(text: str, expected: int) -> None:
    assert word_count(text) == expected
