class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1
        # [3,4,5,6,1,2]
        while l < r:
            m = (l + r) // 2
            if nums[m] == target: return m
            if nums[m] > target:
                edgeValue = nums[0]
                if edgeValue > target:
                    l = m
                else:
                    r = m - 1
            else:
                edgeValue = nums[len(nums) - 1]
                if edgeValue < target:
                    r = m - 1
                else:
                    l = m
        
        return -1