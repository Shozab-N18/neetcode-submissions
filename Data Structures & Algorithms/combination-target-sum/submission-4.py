class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        curr = []
        # time: O(n * 2^n)
        # space: O(n * 2^n)
        def dfs(start, rem):
            if rem == 0:
                res.append(curr.copy())
                return
            
            if rem < 0 or start >= len(nums):
                return
            
            for i in range(start, len(nums)):
                curr.append(nums[i])
                dfs(i, rem - nums[i])
                curr.pop()
        dfs(0, target)
        return res