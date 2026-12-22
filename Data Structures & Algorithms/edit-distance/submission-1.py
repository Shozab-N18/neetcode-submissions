class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        cache = {}
        # lake, make
        def dfs(i, j):
            if i == len(word1):
                return len(word2) - j
            if j == len(word2):
                return len(word1) - i
            if (i, j) in cache:
                return cache[(i, j)]
            
            if word1[i] == word2[j]:
                return dfs(i + 1, j + 1)
            
            insert = 1 + dfs(i, j + 1)
            delete = 1 + dfs(i + 1, j)
            replace = 1 + dfs(i + 1, j + 1)
            
            cache[(i, j)] = min(insert, delete, replace)
            return cache[(i, j)]
        
        return dfs(0, 0)
            
