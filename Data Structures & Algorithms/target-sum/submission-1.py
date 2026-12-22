class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        cache = {}
        def dfs(i, rem):
            if i == len(nums):
                return 1 if rem == 0 else 0
            
            if (i, rem) in cache:
                return cache[(i, rem)]
            
            ways = 0
            for choice in [1, -1]:
                ways += dfs(i + 1, rem - choice * nums[i])
            cache[(i, rem)] = ways
            return ways
        return dfs(0, target)