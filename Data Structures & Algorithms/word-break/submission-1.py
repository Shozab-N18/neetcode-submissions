class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        cache = {}

        def dfs(i):
            if i == len(s):
                return True
            
            if i in cache:
                return cache[i]
            
            for word in wordDict:
                if s[i:].startswith(word):
                    j = i + len(word)
                    cache[i] = dfs(j)
                    if cache[i]:
                        return True
            return False
        return dfs(0)