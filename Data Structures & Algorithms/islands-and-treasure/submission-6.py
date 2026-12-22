class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS, COLS = len(grid), len(grid[0])
        directions = [(1,0),(0,1),(-1,0),(0,-1)]
        
        queue = deque()

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    queue.append((r,c, 0))
        
        visited = set()
        while queue:
            r, c, distance = queue.popleft()
            grid[r][c] = distance

            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if (ROWS > nr >= 0 and COLS > nc >= 0 and
                    (nr, nc) not in visited and 
                    grid[nr][nc] == 2147483647
                ):
                    visited.add((nr, nc))
                    queue.append((nr,nc, distance + 1))
        




