class Solution:
    def rob(self, nums: List[int]) -> int:
        cache = {}

        def dfs(i, total):
            if i >= len(nums):
                return total
            
            if i in cache:
                return cache[i]
            
            take = dfs(i + 2, total + nums[i])
            skip = dfs(i + 1, total)

            cache[i] = max(take, skip)
            return cache[i]
        return max(dfs(0, 0), dfs(1, 0))