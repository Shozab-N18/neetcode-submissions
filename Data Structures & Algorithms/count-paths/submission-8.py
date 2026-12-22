class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # dp[i][j] = sum(dp[i][j + 1], dp[i+1][j])

        memo = {}
        def dfs(i,j):
            if i == m - 1 or j == n - 1:
                return 1
            if (i,j) in memo:
                return memo[(i,j)]
            
            memo[(i,j)] = dfs(i, j+1) + dfs(i+1, j)
            return memo[(i,j)]
        return dfs(0,0)
            