class Solution:
    def jump(self, nums: List[int]) -> int:
        res = 0
        l = r = 0
        # [2,1,3,4]
        while r < len(nums) - 1:
            furthestReach = 0
            for i in range(l, r + 1):
                furthestReach = max(furthestReach, i + nums[i])
            
            l = r + 1
            r = furthestReach
            res += 1
        return res
