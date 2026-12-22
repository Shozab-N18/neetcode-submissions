class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        directions = [(1,0),(0,1),(0,-1),(-1,0)]
        ROWS, COLS = len(grid), len(grid[0])

        q = deque()
        freshCount = 0

        def isValid(r,c):
            return (r >= 0 and c >= 0 and
            r < ROWS and c < COLS)

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    q.append((r,c))
                elif grid[r][c] == 1:
                    freshCount += 1 
        
        time = 0
        while q and freshCount > 0:
            for _ in range(len(q)):
                r, c = q.popleft()

                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if isValid(nr, nc) and grid[nr][nc] == 1:
                        q.append((nr, nc))
                        grid[nr][nc] = 2
                        freshCount -= 1
            time += 1
        return time if freshCount == 0 else -1
                    