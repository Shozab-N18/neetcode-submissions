class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        res = []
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

        def dfs(start, curr):
            if start == len(digits):
                res.append("".join(curr))
                return
            
            letters = numToLetter[int(digits[start])]
            for letter in letters:
                curr.append(letter)
                dfs(start + 1, curr)
                curr.pop()
            
        dfs(0, [])
        return res
