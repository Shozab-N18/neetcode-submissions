class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        cache = {}

        def dfs(i, total):
            if i in cache:
                return cache[(i, total)]
            
            if i >= n:
                return total
            
            a = dfs(i + 1, total + cost[i])
            b = dfs(i + 2, total + cost[i])

            cache[(i, total)] = min(a, b)
            return cache[(i, total)]
        
        return min(dfs(0, 0), dfs(1, 0))