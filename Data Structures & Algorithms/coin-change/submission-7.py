class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        cache = {}

        def dfs(rem):
            if rem == 0:
                return 0
            
            if rem < 0:
                return float('inf')
            
            if rem in cache:
                return cache[rem]
            
            used = float('inf')
            for c in coins:
                used = min(1 + dfs(rem - c), used)
            
            cache[rem] = used
            return used
        
        res = dfs(amount)
        return res if res != float('inf') else -1