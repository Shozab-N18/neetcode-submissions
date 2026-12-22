class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        cache = {}

        def dfs(target):
            if target == 0:
                return 0
            if target < 0:
                return float('inf')
            if target in cache:
                return cache[target]
            
            localMin = float('inf')
            for coin in coins:
                localMin = min(localMin, 1 + dfs(target - coin))

            cache[target] = localMin
            return localMin
        res = dfs(amount)
        return res if res != float('inf') else -1