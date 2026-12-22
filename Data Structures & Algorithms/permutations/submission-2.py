class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        used = set()

        def dfs(curr):
            if len(curr) == len(nums):
                res.append(curr.copy())
                return
            
            for i in range(len(nums)):
                if nums[i] in used:
                    continue
                
                used.add(nums[i])
                curr.append(nums[i])
                dfs(curr)
                used.remove(nums[i])
                curr.pop()
        dfs([])
        return res