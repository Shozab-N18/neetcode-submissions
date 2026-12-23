class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = 0
        l = 0
        r = 0
        freqMap = {}    

        while r < len(s):
            
            freqMap[s[r]] = freqMap.get(s[r], 0) + 1

            while (r - l + 1) - max(freqMap.values()) > k:
                freqMap[s[l]] -= 1
                l += 1
            res = max(res, r - l + 1)
            r += 1
        return res