class Solution:
    def countSubstrings(self, s: str) -> int:
        # dp[l][r] = s[l] == r AND dp[l+1][r-1]

        memo = {}

        def dfs(l, r):
            if l >= r:
                return True

            if (l,r) in memo:
                return memo[(l,r)]
            
            memo[(l,r)] = (
                s[l] == s[r] and dfs(l + 1, r - 1)
            )
            return memo[(l, r)]
        
        count = 0
        
        for i in range(len(s)):
            for j in range(i, len(s)):
                if dfs(i, j):
                    count += 1
        return count