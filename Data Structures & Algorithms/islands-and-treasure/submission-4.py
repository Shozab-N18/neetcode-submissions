class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS, COLS = len(grid), len(grid[0])
        directions = [(1,0),(0,1),(-1,0),(0,-1)]
        queue = deque()
        INF = 2147483647 

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    queue.append((r, c))
        
        while queue:
            r, c = queue.popleft()
            
            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if (nr < 0 or nc < 0 or nr >= ROWS or nc >= COLS):
                    continue

                if grid[nr][nc] != INF:
                    continue
                    
                grid[nr][nc] = grid[r][c] + 1
                queue.append((nr, nc))
            
