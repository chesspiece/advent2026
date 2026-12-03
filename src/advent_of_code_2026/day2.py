def day2_part1() -> None:
    color_codes = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    cycle_length = 6
    all_moves = 0
    curr_pos = 0
    with open("./inputs/day02.txt", "r") as f:
        input = f.readline().strip()
        for instruction in input:
            diff = color_codes[instruction] - curr_pos
            if diff < 1:
                diff = cycle_length + diff
            all_moves += diff
            curr_pos = color_codes[instruction]
    print(all_moves)
