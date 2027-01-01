class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        directions = [(1,0),(0,1),(-1,0),(0,-1)]

        visited = set()
        def dfs(r, c):
            if (r < 0 or c < 0 or
                r >= ROWS or c >= COLS
                or grid[r][c] == 0
                or (r,c) in visited
            ):
                return 0
            
            visited.add((r, c))
            area = 1
            for dr, dc in directions:
                newR, newC = r + dr, c + dc
                area += dfs(newR, newC)
            
            visited.remove((r, c))
            return area
        
        res = 0
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    res = max(res, dfs(r,c))
        return res
                    