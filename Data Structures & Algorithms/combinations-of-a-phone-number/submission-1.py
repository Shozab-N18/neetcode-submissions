class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        numToLetter = {
            2: "abc",
            3: "def",
            4: "ghi",
            5: "jkl",
            6: "mno",
            7: "pqrs",
            8: "tuv",
            9: "wxyz"
        }

        res = []

        def dfs(start, exp):
            if start >= len(digits):
                res.append(exp)
                return
            
            for ch in numToLetter[int(digits[start])]:
                dfs(start + 1, exp + ch)
        
        dfs(0, "")
        return res