class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res = []
        path = []
        def dfs(i, rem):
            if rem == 0:
                res.append(path.copy())
                return 
            if i >= len(candidates) or rem < 0:
                return 

            for j in range(i, len(candidates)):
                if j > i and candidates[j] == candidates[j - 1]:
                    continue
                path.append(candidates[j])
                dfs(j + 1, rem - candidates[j])
                path.pop()
            
        dfs(0, target)
        return res


