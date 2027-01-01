class TimeMap:
    def __init__(self):
        self.timeMap = {} # {key -> [(value, timestamp)]}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.timeMap:
            self.timeMap[key] = []
        self.timeMap[key].append((value, timestamp))

    def get(self, key: str, timestamp: int) -> str:
        values = self.timeMap[key]
        l, r = 0, len(values) - 1
        while l < r:
            m = (l + r) // 2

            _, prevTime = values[m]
            if prevTime <= timestamp:
                l = m + 1
            else:
                r = m - 1
        return values[l][0]


        
