class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        currMax = 0 # will hold the current max
        seen = {} # all the currently seen values to the left
        for i in range(len(prices)):
            # i will represent the current selling value
            if seen:
                # will check if theres a value first
                if prices[i] - min(seen.values()) > currMax:
                    currMax = prices[i] - min(seen.values())
            seen[i] = prices[i]
        
        return currMax

            
