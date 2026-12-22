class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # 2,0,0,1,4
        target_i = len(nums) - 1
        for i in range(len(nums) - 2, -1, -1):
            if i + nums[i] >= target_i:
                target_i = i
        return target_i == 0