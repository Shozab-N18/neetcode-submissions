class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        candidates.sort()

        def dfs(start, curr, remaining):
            if remaining == 0:
                res.append(curr.copy())
                return
            
            if remaining < 0 or start >= len(candidates):
                return
            
            for i in range(start, len(candidates)):
                if i > start and candidates[i] == candidates[i -1]:
                    continue
                curr.append(candidates[i])
                dfs(i + 1, curr, remaining - candidates[i])
                curr.pop()
        dfs(0, [], target)
        return res