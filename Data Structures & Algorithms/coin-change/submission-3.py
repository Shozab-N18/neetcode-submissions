class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        cache = {}
        coins.sort()

        def dfs(i, target):
            if target == 0:
                return 0
            if i >= len(coins) or target < 0:
                return float('inf')
            if target in cache:
                return cache[target]
            
            take = 1 + dfs(i, target - coins[i])
            skip = dfs(i + 1, target)
            cache[target] = min(take, skip)
            return cache[target]
        res = dfs(0, amount)
        return res if res != float('inf') else -1