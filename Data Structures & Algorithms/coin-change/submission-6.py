class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        if not coins or amount < 0:
            return -1
        
        if amount == 0: return 0

        memo = {}

        def dfs(rem):
            if rem == 0:
                return 0
            
            if rem < 0:
                return float('inf')
            
            if rem in memo:
                return memo[rem]
            
            minPath = float('inf')
            for coin in coins:
                minPath = min(minPath, 1 + dfs(rem - coin))
            
            memo[rem] = minPath
            return memo[rem]
        
        res = dfs(amount)
        return res if res != float('inf') else -1