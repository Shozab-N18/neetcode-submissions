class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        n = len(candidates)
        candidates.sort()

        def dfs(start, cur, rem):
            if rem == 0:
                res.append(cur.copy())
                return
            
            if start >= n or rem < 0:
                return

            for i in range(start, n):
                if i > start and candidates[i] == candidates[i - 1]:
                    continue
                cur.append(candidates[i])
                dfs(i + 1, cur, rem - candidates[i])
                cur.pop()
        dfs(0, [], target)
        return res