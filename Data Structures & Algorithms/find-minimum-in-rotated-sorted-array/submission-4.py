class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums) - 1
        while l < r:
            m = (r + l) // 2
            if nums[m] >= nums[l]:
                l = m + 1
            else:
                r = m
        return nums[l]