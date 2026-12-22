class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        maxLen = 0
        freqMap = {} # char -> freq
        l = 0
        maxf = 0
        for r in range(len(s)):
            freqMap[s[r]] = 1 + freqMap.get(s[r], 0)
            maxf = max(maxf, freqMap[s[r]])
            while (r - l + 1) - maxf > k:
                freqMap[s[l]] -= 1
                l += 1
            maxLen = max(maxLen, r - l + 1)
        return maxLen