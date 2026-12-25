class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        directions = [(1, 0), (0, 1), (-1, 0), (0,-1)]
        m, n = len(grid), len(grid[0])

        def bfs(x, y):
            if x < 0 or x >= m or y < 0 or y >= n or grid[x][y] == "0":
                return 
            
            grid[x][y] = "0"
            for dx, dy in directions:
                bfs(x + dx, y + dy)
        
        count = 0
        for x in range(m):
            for y in range(n):
                if grid[x][y] == "1":
                    bfs(x, y)
                    count += 1
        return count