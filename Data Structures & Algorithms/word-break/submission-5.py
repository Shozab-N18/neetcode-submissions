class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        memo = {}

        def dfs(i):
            if i >= len(s):
                return True
            
            if i in memo:
                return memo[i]
            
            for word in wordDict:
                j = i + len(word)
                if s[i:j] == word:
                    memo[i] = dfs(j)
                    if memo[i]: return True
            
            memo[i] = False
            return memo[i]
        return dfs(0)
