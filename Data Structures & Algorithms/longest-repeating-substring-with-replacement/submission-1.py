class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        maxLen = 0
        freqMap = {} # char -> freq
        l = 0

        for r in range(len(s)):
            freqMap[s[r]] = 1 + freqMap.get(s[r], 0)

            while (r - l + 1) - max(freqMap.values()) > k:
                freqMap[s[l]] -= 1
                l += 1
            maxLen = max(maxLen, r - l + 1)
        return maxLen