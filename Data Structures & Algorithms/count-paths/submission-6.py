class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [1] * n

        for _ in range(1, m):
            for c in range(n - 2, -1, -1):
                dp[c] += dp[c + 1]
        return dp[0]