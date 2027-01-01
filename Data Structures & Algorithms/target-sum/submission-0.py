class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        cache = {}
        def dfs(i, target):
            if i >= len(nums) or target < 0:
                return 0
            
            if target == 0 and i == len(nums):
                return 1
            
            if (i, target) in cache:
                return cache[(i, target)]
            
            ways = 0
            for choice in [1, -1]:
                ways += dfs(i + 1, target - choice * nums[i])
            cache[(i, target)] = ways
            return ways
        return dfs(0, target)