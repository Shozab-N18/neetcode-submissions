class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        cache = {}

        def dfs(i):
            # dp[i] =
            # length of longest increasing subsequence starting at index i (including nums[i])
            #
            # dp[i] = max(1 + dp[j]) for all j > i where nums[j] > nums[i]

            if i in cache:
                return cache[i]

            LIS = 1

            for j in range(i + 1, len(nums)):
                if nums[j] > nums[i]:
                    LIS = max(LIS, 1 + dfs(j))

            cache[i] = LIS
            return LIS

        return max(dfs(i) for i in range(len(nums)))