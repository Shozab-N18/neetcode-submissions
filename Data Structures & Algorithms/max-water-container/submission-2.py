class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxVol = 0
        l = 0
        r = len(heights) - 1
        while l < r:
            vol = (r - l) * min(heights[l], heights[r])
            maxVol = max(maxVol, vol)
            
            if heights[l + 1] > heights [r - 1]:
                l += 1
            else:
                r -= 1
        return maxVol

