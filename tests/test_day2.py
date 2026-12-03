import pytest
from pytest_mock import MockerFixture

from advent_of_code_2026.day2 import day2_part2

SAMPLE_INPUT ="obbvb"

def test_day2_part1(
    capsys: pytest.CaptureFixture[str], mocker: MockerFixture
) -> None:
    mocker.patch("builtins.open", mocker.mock_open(read_data=SAMPLE_INPUT))
    result = day2_part1()

    captured = capsys.readouterr()
    assert result is None
    assert captured.out == "16\n"
