class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        memo = {}

        def dfs(i, buying):
            if i >= len(prices):
                return 0
            
            if (i, buying) in memo:
                return memo[(i, buying)]
            
            keep = dfs(i + 1, buying)
            if buying:
                buy = dfs(i + 1, False) - prices[i]
                memo[(i, buying)] = max(buy, keep)
            else:
                sell = dfs(i + 2, True) + prices[i]
                memo[(i, buying)] = max(keep, sell)
            
            return memo[(i, buying)]
        
        return dfs(0, True)