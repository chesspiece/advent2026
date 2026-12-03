from collections import defaultdict


def next_closest_move(
    curr_pos: int, all_moves: dict[str, int]
) -> tuple[str, int] | None:
    color_lane = "roygbv"
    shifted_lane = color_lane[curr_pos::] + color_lane[0:curr_pos]
    for idx, val in enumerate(shifted_lane):
        if all_moves[val] > 0:
            all_moves[val] -= 1
            return val, 6 - idx
    return None


def day2_part1() -> None:
    color_codes = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    cycle_length = 6
    all_moves = 0
    curr_pos = 0
    instructon_counter: dict[str, int] = defaultdict(lambda: 0)
    with open("./inputs/day02.txt", "r") as f:
        input = f.readline().strip()
        for instruction in input:
            instructon_counter[instruction] += 1
            diff = color_codes[instruction] - curr_pos
            if diff < 1:
                diff = cycle_length + diff
            all_moves += diff
            curr_pos = color_codes[instruction]
    curr_pos = 0
    all_moves_p2 = 0
    while tuple := next_closest_move(curr_pos, instructon_counter):
        next_pos, move = tuple
        all_moves_p2 += move
        curr_pos = color_codes[next_pos]
    print(all_moves)
    print(all_moves_p2)
