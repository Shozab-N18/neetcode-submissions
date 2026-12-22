class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        
        def dfs(openCnt, closedCnt, exp):
            if len(exp) >= 2*n:
                res.append(exp)
                return
            
            if openCnt < n:
                dfs(openCnt + 1, closedCnt, exp + "(")
            if closedCnt < openCnt:
                dfs(openCnt, closedCnt + 1, exp + ")")
            
        dfs(0,0, "")
        return res