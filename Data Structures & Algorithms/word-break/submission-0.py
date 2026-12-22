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
                    cache[j] = dfs(j)
                    if cache[j]:
                        return True
            return False
        return dfs(0)