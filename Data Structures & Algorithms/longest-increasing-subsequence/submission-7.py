class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        cache = {}

        def dfs(i, prev):
            if i == len(nums):
                return 0

            if (i, prev) in cache:
                return cache[(i, prev)]

            LIS = 0

            for j in range(i, len(nums)):
                if nums[j] > prev:
                    LIS = max(LIS, 1 + dfs(j + 1, nums[j]))

            cache[(i, prev)] = LIS
            return LIS

        return dfs(0, float('-inf'))