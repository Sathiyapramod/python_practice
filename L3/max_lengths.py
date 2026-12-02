from typing import List


def max_lengths(names: List[str]):
    if len(names) == 0:
        return -1
    else:
        l = len(names[0])
        for i in range(1, len(names), +1):
            if len(names[i]) > l:
                l = len(names[i])

        print(l)


max_lengths(["Apple", "Mango", "Kiwizzzzz"])
