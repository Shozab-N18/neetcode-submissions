class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS, COLS = len(grid), len(grid[0])
        directions = [(1,0),(0,1),(-1,0),(0,-1)]

        def dfs(r, c):
            if (r < 0 or c < 0 or
                r >= ROWS or c >= COLS or
                grid[r][c] == -1):
                return
            
            if grid[r][c] == 2147483647:
                return 0
            
            minPath = float('inf')
            
            for dr, dc in directions:
                dfsRes = dfs(r + dr, c + dc)
                minPath = min(minPath, 1 + dfsRes if dfsRes else 0)
            
            grid[r][c] = minPath
            return minPath
        
        for r in range(ROWS):
            for c in range(COLS):
                dfs(r, c)