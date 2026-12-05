def day2_part1_part2() -> None:
    color_codes = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    cycle_length = 6
    all_moves = 0
    curr_pos = 0
    farthest_backward = 0
    with open("./inputs/day02.txt", "r") as f:
        instructions = f.readline().strip()
        for instruction in instructions:
            next_pos = color_codes[instruction]
            diff = next_pos - curr_pos
            if diff < 1:
                diff = cycle_length + diff
            all_moves += diff
            curr_pos = next_pos
            farthest_backward = max(farthest_backward, -next_pos % cycle_length)

    print(all_moves)
    print(cycle_length * len(instructions) - farthest_backward)
