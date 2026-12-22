from collections import defaultdict
from typing import List

class CountSquares:
    def __init__(self):
        self.ptsCount = defaultdict(int)

    def add(self, point: List[int]) -> None:
        self.ptsCount[tuple(point)] += 1

    def count(self, point: List[int]) -> int:
        px, py = point
        res = 0

        items = list(self.ptsCount.items())  # freeze snapshot

        for (x, y), c in items:
            if abs(x - px) != abs(y - py) or x == px or y == py:
                continue

            res += (
                self.ptsCount[(x, py)] *
                self.ptsCount[(px, y)] *
                c
            )

        return res