class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        directions = [(1,0),(0,1),(0,-1),(-1,0)]
        ROWS, COLS = len(heights), len(heights[0])

        pacific, atlantic = set(), set()

        def isValid(r,c):
            return (r >= 0 and c >= 0 and
            r < ROWS and c < COLS)
        
        def dfs(r, c, visited):
            visited.add((r, c))

            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if isValid(nr, nc) and (nr, nc) not in visited and heights[nr][nc] >= heights[r][c]:
                    dfs(nr, nc, visited)
        
        for c in range(COLS):
            dfs(0, c, pacific)
            dfs(ROWS - 1, c, atlantic)
        
        for r in range(ROWS):
            dfs(r, 0, pacific)
            dfs(r, COLS - 1, atlantic)
        
        res = []
        for r in range(ROWS):
            for c in range(COLS):
                if (r, c) in atlantic and (r,c) in pacific:
                    res.append([r, c])
        return res