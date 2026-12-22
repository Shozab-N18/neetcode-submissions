class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []

        def isPalindrome(sub):
            return sub == sub[::-1]

        def dfs(start, curr):
            if start == len(s):
                res.append(curr.copy())
                return
            
            for i in range(start, len(s)):
                substr = s[start:i+1]
                if isPalindrome(substr):
                    curr.append(substr)
                    dfs(i+1, curr)
                    curr.pop()

        dfs(0, [])
        return res
