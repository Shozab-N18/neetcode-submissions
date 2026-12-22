class Solution:
    def checkValidString(self, s: str) -> bool:
        memo = {} 

        def dfs(i, balance):
            if i >= len(s):
                return balance == 0
            
            if (i, balance) in memo:
                return memo[(i, balance)]
            
            skip, left, right = False, False, False
            if s[i] == "*":
                skip = dfs(i + 1, balance)
                left = dfs(i + 1, balance + 1)
                if balance > 0:
                    right = dfs(i + 1, balance - 1)
            elif s[i] == "(":
                left = dfs(i + 1, balance + 1)
            elif s[i] == ")" and balance > 0:
                right = dfs(i + 1, balance - 1)
            
            memo[(i, balance)] = skip or left or right
            return memo[(i, balance)]
            
        return dfs(0, 0)