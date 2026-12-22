class Solution:
    def numDecodings(self, s: str) -> int:
        # dp[i] = dp[i + 1] + dp[i + 2] if valid word
        memo = {}
        def dfs(i):
            if i >= len(s):
                return 1
            
            if s[i] == '0':
                return 0
            
            if i in memo:
                return memo[i]
            
            ways = dfs(i + 1)
            if 10 <= int(s[i:i+2]) <= 26:
                ways += dfs(i + 2)
            
            memo[i] = ways
            return memo[i]
        
        return dfs(0)