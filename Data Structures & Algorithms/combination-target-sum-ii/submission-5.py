class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res = []
        curr = []
        # time: O(N^(t/m))
        # space: O(t/m)
        def dfs(start, rem):
            if rem == 0:
                res.append(curr.copy())
                return
            
            if rem < 0 or start >= len(candidates):
                return
            
            for i in range(start, len(candidates)):
                if i > start and candidates[i] == candidates[i-1]:
                    continue
                curr.append(candidates[i])
                dfs(i + 1, rem - candidates[i])
                curr.pop()
        dfs(0, target)
        return res