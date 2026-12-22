class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        cache = {}
        def dfs(i, rem):
            if i == len(nums):
                return 1 if rem == 0 else 0
            
            if (i, rem) in cache:
                return cache[(i, rem)]
            
            ways = dfs(i + 1, rem - nums[i])   # choose +
            ways += dfs(i + 1, rem + nums[i])  # choose -

            cache[(i, rem)] = ways
            return ways
        return dfs(0, target)