import pytest
from pytest_mock import MockerFixture

from advent_of_code_2026.day1 import day1_part1_part2

SAMPLE_INPUT = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""


def test_day1_part1_prints_sample_answer(
    capsys: pytest.CaptureFixture[str], mocker: MockerFixture
) -> None:
    mocker.patch("builtins.open", mocker.mock_open(read_data=SAMPLE_INPUT))
    result = day1_part1_part2()

    captured = capsys.readouterr()
    assert result is None
    assert captured.out == "186276\n193050\n"
