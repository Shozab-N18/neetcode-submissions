class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        return max(
            self.helper(nums[1:]), 
            self.helper(nums[:len(nums) - 1])
        )
    
    def helper(self, nums:List[int]) -> int:
        if not nums:
            return 0
        
        n = len(nums)

        prev2, prev1 = 0, 0
        for num in nums:
            prev1, prev2 = max(prev1, prev2 + num), prev1
        return prev1
            
