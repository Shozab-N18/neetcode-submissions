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

            path.append(candidates[i])
            take = dfs(i + 1, rem - candidates[i])
            path.pop()

            # SKIP ALL DUPLICATES
            j = i + 1
            while j < len(candidates) and candidates[j] == candidates[j-1]:
                j += 1
            skip = dfs(j, rem)
            
        dfs(0, target)
        return res


