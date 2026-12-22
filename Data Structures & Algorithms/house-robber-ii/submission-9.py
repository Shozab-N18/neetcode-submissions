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
        
        memo = {}
        n = len(nums)

        def dfs(i):
            if i >= n:
                return 0
            
            if i in memo:
                return memo[i]
            skip = dfs(i + 1)
            take = dfs(i + 2) + nums[i]
            maxCost = max(take, skip)
            
            memo[i] = maxCost
            return memo[i]
        
        return dfs(0)
