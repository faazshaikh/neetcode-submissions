class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        i = 0              # buy pointer
        j = 1              # sell pointer

        while j < len(prices):
            if prices[j] < prices[i]:
                i = j      # found cheaper buy day
            else:
                profit = max(profit, prices[j] - prices[i])
            j += 1

        return profit