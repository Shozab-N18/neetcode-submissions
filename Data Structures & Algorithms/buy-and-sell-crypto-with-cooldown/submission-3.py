class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        memo = {}

        def dfs(i, holding):
            if i >= len(prices):
                return 0
            
            if (i, holding) in memo:
                return memo[(i, holding)]
            
            keep = dfs(i + 1, holding)
            if holding:
                buy = dfs(i + 1, False) - prices[i]
                memo[(i, holding)] = max(buy, keep)
            else:
                sell = dfs(i + 2, True) + prices[i]
                memo[(i, holding)] = max(keep, sell)
            
            return memo[(i, holding)]
        
        return dfs(0, True)