class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        def dfs(i, target):
            if target == 0:
                return 0
            if i >= len(coins) or target < 0:
                return float('inf')
            
            take = 1 + dfs(i, target - coins[i])
            skip = dfs(i + 1, target)
            return min(take, skip)
        res = dfs(0, amount)
        return res if res != float('inf') else -1