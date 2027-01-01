class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        res = nums[0]
        # [1,2,3,4]
        while l <= r:
            m = (l + r) // 2
            print(l, r, m, nums[m], nums[m] <= res)
            if nums[m] <= res:
                r = m - 1
                res = nums[m]
            else:
                l = m + 1
        return res