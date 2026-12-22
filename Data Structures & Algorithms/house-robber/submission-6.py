class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        
        a, b = nums[0], max(nums[0], nums[1])

        for i in range(2, len(nums)):
            temp = b
            b = max(b, nums[i] + a)
            a = temp
        
        return b