class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        cache = {}

        def dfs(i, remaining):
            if i >= len(coins):
                return 0
            if remaining == 0:
                return 1
            if remaining < 0:
                return 0
            if (i, remaining) in cache:
                return cache[(i, remaining)]

            take = dfs(i, remaining - coins[i])
            skip = dfs(i + 1, remaining)

            cache[(i, remaining)] = take + skip
            return cache[(i, remaining)]

        return dfs(0, amount)