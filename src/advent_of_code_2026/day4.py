def check_fold(fold_len: int, input: str) -> bool:
    for idx in range(fold_len):
        letter = input[idx]
        for idx2 in range(fold_len + idx, len(input), fold_len):
            new_letter = input[idx2]
            if new_letter == "?":
                continue
            if letter == "?":
                letter = new_letter
            elif letter != new_letter:
                return False
    return True


def day4_part1() -> None:
    sum_instr = 0
    with open("./inputs/day04.txt", "r") as f:
        for line in f:
            line_strp = line.strip()
            for fold_len in range(1, len(line_strp) + 1):
                if check_fold(fold_len, line_strp):
                    sum_instr += fold_len
                    break
    print(sum_instr)


def day4_part2() -> None:
    sum_instr = 0
    with open("./inputs/day04.txt", "r") as f:
        line_strp = f.read().replace("\n", "").strip()
        for fold_len in range(1, len(line_strp) + 1):
            if check_fold(fold_len, line_strp):
                sum_instr += fold_len
                break
    print(sum_instr)
