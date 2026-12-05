def day3_part1() -> None:
    forest_map: list[str] = []
    with open("./inputs/day03.txt", "r") as f:
        for line in f:
            forest_map.append(line.strip())
    num_squares = 0
    max_lines = len(forest_map)
    for line_idx, forest_line in enumerate(forest_map):
        curr_trees: list[int] = []
        for curr_tree_idx, forest_element in enumerate(forest_line):
            if forest_element == "#":
                for first_tree_idx in curr_trees:
                    dist = curr_tree_idx - first_tree_idx
                    if (
                        line_idx + dist < max_lines
                        and forest_map[line_idx + dist][first_tree_idx] == "#"
                        and forest_map[line_idx + dist][curr_tree_idx] == "#"
                    ):
                        num_squares += 1
                curr_trees.append(curr_tree_idx)
    print(num_squares)


def day3_part2() -> None:
    forest_map: list[str] = []
    with open("./inputs/day03.txt", "r") as f:
        for line in f:
            forest_map.append(line.strip())
    num_squares = 0
    max_lines = len(forest_map)
    for line_idx, forest_line in enumerate(forest_map):
        for column_idx, forest_element in enumerate(forest_line):
            if forest_element == "#":
                for line_idx2, forest_line2 in enumerate(
                    forest_map[line_idx:], start=line_idx
                ):
                    for column_idx2, forest_element2 in enumerate(
                        forest_line2[column_idx + 1 :], start=column_idx + 1
                    ):
                        if forest_element2 == "#":
                            dist_x = column_idx2 - column_idx
                            dist_y = line_idx2 - line_idx
                            if (
                                line_idx + dist_x < max_lines
                                and column_idx - dist_y >= 0
                                and forest_map[line_idx + dist_x][column_idx - dist_y]
                                == "#"
                                and line_idx2 + dist_x < max_lines
                                and column_idx2 - dist_y >= 0
                                and forest_map[line_idx2 + dist_x][column_idx2 - dist_y]
                                == "#"
                            ):
                                num_squares += 1
    print(num_squares)
