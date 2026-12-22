class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        n = len(prices)

        for l in range(n):
            r = n - 1
            while l < r:
                profit = max(profit, prices[r] - prices[l])
                r -= 1
        
        return max(0, profit)
