class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []

        def dfs(openCnt, closeCnt, exp):
            if len(exp) == 2*n:
                res.append(exp)
                return
            
            if openCnt < n:
                dfs(openCnt + 1, closeCnt, exp + '(')
            if closeCnt < openCnt:
                dfs(openCnt, closeCnt + 1, exp + ')')

        dfs(0, 0, "")
        return res