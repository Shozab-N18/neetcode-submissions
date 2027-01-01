class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
            
        p1, p2 = nums[0], nums[1]

        for i in range(2, len(nums)):
            print(p1, p2, nums[i], i)
            if i % 2 == 0:
                p1 += nums[i]
            else:
                p2 += nums[i]
        return max(p1, p2)