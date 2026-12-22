class Solution:
    def longestPalindrome(self, s: str) -> str:
        def expand(l, r):
            while l >= 0 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1
            return l, r  # corrected bounds

        res = ""

        for i in range(len(s)):
            # odd length
            l1, r1 = expand(i, i)
            if r1 - l1 - 1 > len(res):
                res = s[l1 + 1:r1]

            # even length
            l2, r2 = expand(i, i + 1)
            if r2 - l2 - 1 > len(res):
                res = s[l2 + 1:r2]

        return res