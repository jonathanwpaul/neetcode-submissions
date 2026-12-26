class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxP = 0
        for b in range(len(prices) - 1):
            for s in range(b + 1, len(prices)):
                if (d:=(prices[s] - prices[b])) > maxP:
                    maxP = d


        return maxP

        