class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        directions = [(1,0),(0,1),(0,-1),(-1,0)]
        ROWS, COLS = len(grid), len(grid[0])

        q = deque() # (row, col)
        freshFruit = 0

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    q.append((r, c))
                elif grid[r][c] == 1:
                    freshFruit += 1

        time = 0    
        while q and freshFruit > 0:
            for _ in range(len(q)):
                r, c = q.popleft()

                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if (0 <= nr < ROWS and 0 <= nc < COLS and 
                    grid[nr][nc] == 1):
                        q.append((nr, nc))
                        grid[nr][nc] = 2
                        freshFruit -= 1
            
            time += 1
        return time if freshFruit == 0 else -1