class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        def dfs(i, total):
            if i >= len(nums):
                return total
            skip = dfs(i + 1, total)
            take = dfs(i + 2, total + nums[i])
            return max(skip, take)
        return dfs(0, 0)