class Solution:
    def longestPalindrome(self, s: str) -> str:
        # dp[i][j] = dp[i + 1][j - 1] AND s[i] == s[j]
        n = len(s)
        memo = {}
        
        def dfs(i, j):
            if i >= j:
                return True
            if i >= n or j >=n:
                return False
            
            if (i, j) in memo:
                return memo[(i, j)]
            
            memo[(i, j)] = s[i] == s[j] and dfs(i + 1, j - 1)
            return memo[(i, j)]
        best = (0, 0)

        for i in range(n):
            for j in range(i, n):
                if dfs(i, j):
                    if j - i > best[1] - best[0]:
                        best = (i, j)
        return s[best[0]:best[1] + 1]