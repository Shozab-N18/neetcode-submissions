class TimeMap:

    def __init__(self):
        self.keyStore = {} # {key -> timestamp -> [values]}

    def set(self, key: str, value: str, timestamp: int) -> None:  
        if key not in self.keyStore:
            self.keyStore[key] = {}
        if timestamp not in self.keyStore[key]:
            self.keyStore[key][timestamp] = []
        self.keyStore[key][timestamp].append(value)

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.keyStore:
            return ""
        
        latest = 0
        for t in self.keyStore[key]:
            if t <= timestamp:
                latest = max(latest, t)
        
        return "" if latest == 0 else self.keyStore[key][latest][-1]