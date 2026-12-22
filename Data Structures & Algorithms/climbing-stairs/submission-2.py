class Solution:
    def climbStairs(self, n: int) -> int:
        cache = {}
        def dfs(i):
            if i == 1:
                return 1
            elif i == 2:
                return 2
            if i in cache:
                return cache[i]
            ways = dfs(i - 1) + dfs(i - 2)
            if i not in cache:
                cache[i] = ways
            return ways
        
        return dfs(n)