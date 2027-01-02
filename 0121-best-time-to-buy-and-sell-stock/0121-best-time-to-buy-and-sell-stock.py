class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        # prof = prices[r] - prices[l]
        l = 0 
        res = 0
        for r in range(1, len(prices)):
            res = max(res, prices[r]-prices[l])
            if prices[l] > prices[r]:
                l = r 
        return res 



