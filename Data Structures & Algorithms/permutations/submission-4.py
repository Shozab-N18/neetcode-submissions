class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        used = set()
        def dfs(path):
            if len(path) == len(nums):
                res.append(path.copy())
                return
            
            for i, num in enumerate(nums):
                if i not in used:
                    path.append(num)
                    used.add(i)
                    dfs(path)
                    path.pop()
                    used.remove(i)
        
        dfs([])
        return res
                        
            