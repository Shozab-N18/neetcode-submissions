class CountSquares:

    def __init__(self):
        self.freqMap = {} # (x,y) -> count

    def add(self, point: List[int]) -> None:
        self.freqMap[tuple(point)] = 1 + self.freqMap.get(tuple(point), 0)

    def count(self, point: List[int]) -> int:
        x, y = point
        res = 0

        for (x2, y2), c in self.freqMap.items():
            # Check y plane
            if x2 != x or y2 == y:
                continue
            
            dist = abs(y2 - y)
            # check right side
            right = (
                self.freqMap.get((x2 + dist, y2), 0) *
                self.freqMap.get((x2 + dist, y), 0) *
                c
            )

            left = (
                self.freqMap.get((x2 - dist, y2), 0) *
                self.freqMap.get((x2 - dist, y), 0) *
                c
            )

            res += left + right
        return res


# Your DetectSquares object will be instantiated and called as such:
# obj = DetectSquares()
# obj.add(point)
# param_2 = obj.count(point)