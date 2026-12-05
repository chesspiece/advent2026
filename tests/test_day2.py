import pytest
from pytest_mock import MockerFixture

from advent_of_code_2026.day2 import day2_part1_part2

SAMPLE_INPUT = "obbvb"
SAMPLE_INPUT2 = "groovyyoyo"


def test_day2_part1(capsys: pytest.CaptureFixture[str], mocker: MockerFixture) -> None:
    mocker.patch("builtins.open", mocker.mock_open(read_data=SAMPLE_INPUT))
    result = day2_part1_part2()

    captured = capsys.readouterr()
    needed_out = captured.out.strip().split("\n")[0]
    assert result is None
    assert needed_out == "16"


def test_day2_part2(capsys: pytest.CaptureFixture[str], mocker: MockerFixture) -> None:
    mocker.patch("builtins.open", mocker.mock_open(read_data=SAMPLE_INPUT2))
    result = day2_part1_part2()

    captured = capsys.readouterr()
    needed_out = captured.out.strip().split("\n")[1]
    assert result is None
    assert needed_out == "55"
