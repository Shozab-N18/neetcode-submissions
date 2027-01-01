class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        directions = [(1,0),(0,1),(0,-1),(-1,0)]
        ROWS, COLS = len(heights), len(heights[0])
        
        pacific = set()
        atlantic = set()
        
        def dfs(r, c, ocean):
            if (r, c) in ocean:
                return True
            
            if ocean is pacific and (r == 0 or c == 0):
                pacific.add((r,c))
                return True
            
            if ocean is atlantic and (r == ROWS - 1 or c == COLS - 1):
                atlantic.add((r,c))
                return True
            
            ocean.add((r, c))    

            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if (nr >= 0 and nc >= 0 and nr < ROWS and nc < COLS and
                 heights[r][c] >= heights[nr][nc]):
                    if dfs(nr, nc, ocean):
                        return True
            ocean.remove((r, c))
            return False
        
        res = []
        for r in range(ROWS):
            for c in range(COLS):
                dfs(r, c, pacific)
                dfs(r, c, atlantic)
                if (r,c) in pacific and (r,c) in atlantic:
                    res.append((r,c))
        return res
                
            
            
