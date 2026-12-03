import heapq
from collections import defaultdict
from functools import reduce
from itertools import islice


def day1_part1() -> None:
    ROOT_IDX = 0
    ID_IDX = 1
    COUNTER_IDX = 0
    id_counter: dict[int, int] = defaultdict(lambda: 0)
    with open("./inputs/day01.txt", "r") as f:
        for line in f:
            if line.strip():
                id = int(line)
                id_counter[id] += 1
    entries = ((counter, id) for id, counter in id_counter.items())
    h: list[tuple[int, int]] = list(islice(entries, 3))
    h2 = h.copy()
    heapq.heapify(h)
    heapq.heapify_max(h2)
    for counter, id in entries:
        if counter > h[ROOT_IDX][COUNTER_IDX]:
            heapq.heapreplace(h, (counter, id))
        if counter < h2[ROOT_IDX][COUNTER_IDX]:
            heapq.heapreplace_max(h2, (counter, id))
    print(reduce(lambda acc, tpl: acc * tpl[ID_IDX], h, 1))
    print(reduce(lambda acc, tpl: acc * tpl[ID_IDX], h2, 1))


def day1_part2() -> None:
    pass
