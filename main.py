from advent_of_code_2026.day1 import day1_part1_part2
from advent_of_code_2026.day2 import day2_part1_part2
from advent_of_code_2026.day3 import day3_part1, day3_part2
from advent_of_code_2026.day4 import day4_part1, day4_part2

if __name__ == "__main__":
    days_dict = {
        1: [day1_part1_part2],
        2: [day2_part1_part2],
        3: [day3_part1, day3_part2],
        4: [day4_part1, day4_part2],
    }
    choosen_day = int(input().strip())
    try:
        needed_funcs = days_dict[choosen_day]
        for fnc in needed_funcs:
            fnc()
    except KeyError as e:
        print("Error occured. This day is either don't exists or unimplemented")
        print(f"Your input was parsed as {e}")
