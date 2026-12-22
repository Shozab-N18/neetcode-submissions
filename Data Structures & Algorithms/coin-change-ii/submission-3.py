class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        cache = {}
        def dfs(i, rem):
            if i >= len(coins) or rem < 0:
                return 0
            if rem == 0:
                return 1
            
            if (i, rem) in cache:
                return cache[(i, rem)]
            
            take = dfs(i, rem - coins[i])
            skip = dfs(i + 1, rem)
            
            cache[(i, rem)] = take + skip
            return cache[(i, rem)]
        res = dfs(0, amount)
        return res if res > 0 else 0