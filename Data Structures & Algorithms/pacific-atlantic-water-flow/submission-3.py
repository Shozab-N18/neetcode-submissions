class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS, COLS = len(heights), len(heights[0])
        directions = [(1,0),(0,1),(-1,0),(0,-1)]

        def isValid(r, c):
            return r >= 0 and c >= 0 and r < ROWS and c < COLS

        def dfs(r, c, ocean):
            ocean.add((r, c))

            for dr, dc in directions:
                nr, nc = dr + r, dc + c
                if (isValid(nr, nc) and heights[nr][nc] >= heights[r][c] and 
                    (nr, nc) not in ocean):
                    dfs(nr, nc, ocean)
        
        pacific = set()
        atlantic = set()

        for r in range(ROWS):
            dfs(r, 0, pacific)
            dfs(r, COLS - 1, atlantic)
        
        for c in range(COLS):
            dfs(0, c, pacific)
            dfs(ROWS - 1, c, atlantic)
        
        res = []
        for r in range(ROWS):
            for c in range(COLS):
                if (r, c) in atlantic and (r, c) in pacific:
                    res.append((r, c))
        return res
       