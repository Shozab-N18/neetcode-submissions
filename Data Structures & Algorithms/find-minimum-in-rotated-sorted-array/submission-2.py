class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        res = nums[0]
        # [2,1]
        while l <= r:
            m = (l + r) // 2
            isDesc = True if m < len(nums) - 1 and nums[m + 1] < nums[m] else False
            if nums[m] <= res and not isDesc:
                r = m - 1
                res = nums[m]
            else:
                l = m + 1
        return res