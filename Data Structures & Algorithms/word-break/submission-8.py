class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        cache = {}
        
        def dfs(i):
            if i == len(s):
                return True
            
            if i > len(s):
                return False
            
            if i in cache:
                return cache[i]
            
            for word in wordDict:
                if s[i: i + len(word)] == word:
                    cache[i] = dfs(i + len(word))
                    if cache[i]:
                        return True
            return cache[i]
        return dfs(0)