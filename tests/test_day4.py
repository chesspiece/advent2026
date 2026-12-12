from pathlib import Path
from unittest.mock import mock_open, patch

import pytest

from advent_of_code_2026.day4 import day4_part1

SAMPLE_INPUT = """\
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""


def test_day4_part1(
    capsys: pytest.CaptureFixture[str],
) -> None:
    open_input = mock_open(read_data=SAMPLE_INPUT)
    with patch("builtins.open", open_input):
        day4_part1()

    open_input.assert_called_once()
    assert Path(open_input.call_args.args[0]) == Path("inputs/day04.txt")
    assert capsys.readouterr().out == "16\n"
