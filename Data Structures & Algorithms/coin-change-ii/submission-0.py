class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        cache = {}
        def dfs(i, target):
            if i >= len(coins) or target < 0:
                return 0
            if target == 0:
                return 1
            
            if (i, target) in cache:
                return cache[(i, target)]
            
            ways = dfs(i, target - coins[i])
            ways += dfs(i + 1, target)
            
            cache[(i, target)] = ways
            return ways
        res = dfs(0, amount)
        return res if res > 0 else 0