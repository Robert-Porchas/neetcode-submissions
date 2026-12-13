class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        currMax = 0 # will hold the current max
        lowest = prices[0] # all the currently seen values to the left
        for i in range(1, len(prices)):
            # i will represent the current selling value
            lowest = min(lowest, prices[i])
            currMax = max(currMax, prices[i] - lowest)
            
        
        return currMax

            
