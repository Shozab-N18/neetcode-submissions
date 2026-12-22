class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        cache = {}
        # dp[i] = max(1 + )
        def dfs(start):
            if start == len(nums):
                return 0
            if start in cache:
                return cache[start]
            LIS = 1
            for i in range(start + 1, len(nums)):
                if nums[i] > nums[start]:
                    LIS = max(LIS, 1 + dfs(i))

            cache[start] = LIS
            return cache[start]
        return max(dfs(i) for i in range(len(nums)))