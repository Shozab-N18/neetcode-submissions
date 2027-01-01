class Solution:
    def climbStairs(self, n: int) -> int:
        memo = {}
        def dfs(i):
            if i in memo:
                return memo[i]
            if i <= 2:
                return i
            
            return dfs(i - 1) + dfs(i - 2)
        
        return dfs(n)