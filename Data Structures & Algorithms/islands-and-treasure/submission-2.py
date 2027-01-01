class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS, COLS = len(grid), len(grid[0])
        directions = [(1,0),(0,1),(-1,0),(0,-1)]

        def dfs(r, c, visited):
            if (r < 0 or c < 0 or
                r >= ROWS or c >= COLS or
                grid[r][c] == -1):
                return
            
            if grid[r][c] == 0:
                return 0
            
            minPath = float('inf')
            
            for dr, dc in directions:
                newR, newC = r + dr, c + c + dc
                if (newR, newC) not in visited:
                    visited.add((newR, newC))
                    dfsRes = dfs(newR, newC, visited)
                    if dfsRes:
                        minPath = min(minPath, 1 + dfsRes)
                    visited.remove((newR, newC))
            
            grid[r][c] = minPath
            return minPath
        
        for r in range(ROWS):
            for c in range(COLS):
                dfs(r, c, set())