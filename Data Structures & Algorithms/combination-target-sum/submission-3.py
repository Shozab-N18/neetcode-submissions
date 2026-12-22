class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        curr = []
        def dfs(i, rem):
            if rem == 0:
                res.append(curr.copy())
                return
            
            if rem < 0 or i >= len(nums):
                return
            
            curr.append(nums[i])
            dfs(i, rem - nums[i])

            curr.pop()
            dfs(i + 1, rem)
        dfs(0, target)
        return res