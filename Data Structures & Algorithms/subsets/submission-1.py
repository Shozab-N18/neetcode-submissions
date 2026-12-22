class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []

        def dfs(i, subSet):
            if i >= len(nums):
                res.append(subSet.copy())
                return
            
            subSet.append(nums[i])
            dfs(i+1, subSet)

            subSet.pop()
            dfs(i+1, subSet)
        dfs(0, [])
        return res
