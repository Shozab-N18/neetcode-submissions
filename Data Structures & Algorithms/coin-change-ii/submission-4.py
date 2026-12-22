class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        cache = {}

        def dfs(i, remaining):
            if remaining == 0:
                return 1
            if remaining < 0:
                return 0
            if (i, remaining) in cache:
                return cache[(i, remaining)]

            ways = 0
            for j in range(i, len(coins)):
                ways += dfs(j, remaining - coins[j])

            cache[(i, remaining)] = ways
            return ways

        return dfs(0, amount)