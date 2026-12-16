class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        for i in range(len(prices)):
            j = i + 1
            
            while j < len(prices):
                tempRes = prices[j] - prices[i]
                if tempRes > profit:
                    profit = tempRes
                j += 1
            
        return profit


    