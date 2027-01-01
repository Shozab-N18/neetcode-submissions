class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS, COLS = len(grid), len(grid[0])
        directions = [(1,0),(0,1),(-1,0),(0,-1)]
        queue = deque()

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    queue.append((r, c, 0))
        
        while queue:
            r, c, level = queue.pop()
            
            if (r < 0 or c < 0 or 
                r >= ROWS or c >= COLS or
                grid[r][c] == -1):
                continue
            
            grid[r][c] = level
            for dr, dc in directions:
                queue.append((r + dr, c + dc, level + 1))
            
