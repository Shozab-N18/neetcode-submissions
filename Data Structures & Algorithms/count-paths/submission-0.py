class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        cache = {}

        def dfs(r, c):
            if r == m - 1 and c == n - 1:
                return 1
            
            if (r, c) in cache:
                return cache[(r, c)]

            ways = 0
            for dr, dc in [(1, 0),(0, 1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n:
                    ways += dfs(nr, nc)
            cache[(r, c)] = ways
            return ways
        
        return dfs(0, 0)