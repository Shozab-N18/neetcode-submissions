class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        directions = [(0, 1), (1, 0), (-1, 0), (0, -1)]

        def dfs(r, c):
            if (r < 0 or c < 0 or 
                r >= ROWS or c >= COLS or
                grid[r][c] != 1
            ):
                return 0
            
            grid[r][c] = 0

            area = 1
            for (dr, dc) in directions:
                nr, nc = r + dr, c + dc
                area += dfs(nr, nc)
            return area
        
        maxArea = 0
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    maxArea = max(maxArea, dfs(r, c))
        return maxArea
                