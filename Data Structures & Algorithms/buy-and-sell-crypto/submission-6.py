class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxP = 0

        l = 0
        for r in range(len(prices)):
            if prices[r] < prices[l]:
                l = r # better buy point
            else:
                maxP = max(maxP, prices[r] - prices[l])
        return maxP