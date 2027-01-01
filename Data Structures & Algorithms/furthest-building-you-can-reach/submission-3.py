class Solution:
    def furthestBuilding(self, heights: List[int], bricks: int, ladders: int) -> int:
        res = 0
        for i in range(len(heights)):
            res = i
            if i == len(heights) - 1: break
            diff = heights[i + 1] - heights[i]
            if diff <= 0:
                continue
            if bricks < 0:
                ladders -= 1
            elif bricks > 0:
                bricks -= diff
            elif ladders > 0:
                ladders -= 1
            else:
                break
        return res