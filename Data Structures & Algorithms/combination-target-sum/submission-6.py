class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        if not nums or target == 0:
            return []
        res = [] 
        path = []
        def dfs(i, rem):
            if rem == 0:
                res.append(path.copy())
                return 
            
            if rem < 0 or i >= len(nums):
                return

            skip = dfs(i + 1, rem)

            path.append(nums[i])
            take = dfs(i, rem - nums[i])
            path.pop()
        
        dfs(0, target)
        return res



            

            

