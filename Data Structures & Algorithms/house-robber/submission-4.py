class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        cache = {}

        def dfs(i):
            if i >= len(nums):
                return 0
            
            if i in cache:
                return cache[i]
            skip = dfs(i + 1)
            take = dfs(i + 2) + nums[i]
            cache[i] = max(skip, take)
            return cache[i]
        return dfs(0)