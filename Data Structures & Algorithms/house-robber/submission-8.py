class Solution:
    def rob(self, nums: List[int]) -> int:
        cache = {}

        def dfs(i):
            if i >= len(nums):
                return 0
            
            if i in cache:
                return cache[i]
            
            take = dfs(i + 2) + nums[i]
            skip = dfs(i + 1)

            cache[i] = max(take, skip)
            return cache[i]
        return max(dfs(0), dfs(1))