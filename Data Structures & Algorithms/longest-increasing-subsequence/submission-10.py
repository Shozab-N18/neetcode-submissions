class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # dp[i] = max(skip, take + 1 for all nums)
        memo = {}

        def dfs(i):
            if i >= len(nums):
                return 0
            
            if i in memo:
                return memo[i]
            
            LIS = 1
            for j in range(i + 1, len(nums)):
                if nums[j] > nums[i]:
                    LIS = max(LIS, 1 + dfs(j))
            
            memo[i] = LIS
            return memo[i]
        
        return max(dfs(i) for i in range(len(nums)))