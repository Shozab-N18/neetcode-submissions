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

        def dfs(start):
            if start >= n:
                return 0
            
            if start in memo:
                return memo[start]
            
            maxCost = 0
            for i in range(start, n):
                maxCost = max(maxCost, dfs(i + 2) + nums[i])
            
            memo[start] = maxCost
            return memo[start]
        
        return dfs(0)
            
