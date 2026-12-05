from pathlib import Path

import pytest

from advent_of_code_2026.day3 import day3_part1


@pytest.mark.parametrize(
    ("forest", "expected"),
    [
        ("#...#\n.....\n.....\n.....\n#...#\n", 1),
        (".#..#\n.....\n.....\n.#..#\n.....\n", 1),
        (".....\n.....\n.##..\n.##..\n.....\n", 1),
        ("#.###\n.##.#\n##.##\n.#.#.\n.##.#\n", 1),
        ("#..#\n.##.\n.##.\n#..#\n", 2),
        ("#...#\n.....\n..#.#\n.....\n#.#.#\n", 2),
        ("#...#..\n.......\n..#...#\n.......\n#...#..\n.......\n..#...#\n", 2),
        (".##..\n.##.#\n.....\n#.##.\n..##.\n", 2),
        ("#.#.#\n.....\n#.#.#\n.....\n#.#.#\n", 5),
        ("#####\n#####\n#####\n#####\n#####\n", 30),
    ],
)
def test_day3_part1(
    forest: str,
    expected: int,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:

    inputs = tmp_path / "inputs"
    inputs.mkdir()
    (inputs / "day03.txt").write_text(forest, encoding="utf-8")
    monkeypatch.chdir(tmp_path)

    day3_part1()

    assert capsys.readouterr().out.splitlines()[0] == str(expected)
