class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        directions = [(0,1), (1,0), (0, -1), (-1, 0)]
        ROWS, COLS = len(grid), len(grid[0])
        minutes = 0
        freshFruits = 0

        q = deque()
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    freshFruits += 1
                if grid[r][c] == 2:
                    q.append((r, c))
        while q and freshFruits > 0:
            for _ in range(len(q)):
                r, c = q.popleft()

                for (dr, dc) in directions:
                    nr, nc = r + dr, c + dc
                    if (nr >= 0 and nc >= 0 and nr < ROWS and nc < COLS and grid[nr][nc] == 1):
                        q.append((nr, nc))
                        grid[nr][nc] = 2
                        freshFruits -= 1
            minutes += 1
        return minutes if freshFruits == 0 else -1
           
            
