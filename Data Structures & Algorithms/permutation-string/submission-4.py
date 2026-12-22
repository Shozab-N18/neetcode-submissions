class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        freqMap = {}
        for c in s1:
            freqMap[c] = freqMap.get(c, 0) + 1

        windowMap = {}
        l = 0

        for r in range(len(s2)):
            c = s2[r]
            windowMap[c] = windowMap.get(c, 0) + 1

            while windowMap.get(c, 0) > freqMap.get(c, 0):
                windowMap[s2[l]] -= 1
                if windowMap[s2[l]] == 0:
                    del windowMap[s2[l]]
                l += 1

            if freqMap == windowMap:
                return True

        return False