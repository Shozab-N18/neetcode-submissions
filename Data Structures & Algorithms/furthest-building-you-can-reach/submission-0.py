class Solution:
    def furthestBuilding(self, heights: List[int], bricks: int, ladders: int) -> int:
        
        memo = {}

        def dfs(i, b, l):
            if b == 0 and l == 0 and i < len(heights) -1 and heights[i+1] > heights[i]:
                return i
            
            if i >= len(heights) - 1:
                return len(heights) - 1
            
            if (i, b, l) in memo:
                return memo[(i, b, l)] 
            
            free = 0
            if heights[i+1] < heights[i]:
                free = dfs(i + 1, b, l)
            
            useBrick, useLadder = i, i
            bricksRequired = heights[i+1] - heights[i]
            if b >= bricksRequired:
                useBrick = dfs(i + 1, b - bricksRequired, l)
            
            if l > 0:
                useLadder = dfs(i + 1, b, l - 1)
            
            memo[(i, b, l)] = max(useBrick, useLadder, free)
            return memo[(i, b, l)]
        
        return dfs(0, bricks, ladders)
            
            