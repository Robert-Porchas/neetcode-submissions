class Solution:
    def trap(self, height: List[int]) -> int:
        lr = [0] * len(height) # will hold the left to right values
        rl = [0] * len(height) # will hold the right to left values
        lrMax = 0
        rlMax = 0
        for i in range(len(height)):
            if(height[i] > lrMax):
                lrMax = height[i]
            lr[i] = lrMax
        for i in range(len(height) - 1, -1, -1):
            if(height[i] > rlMax):
                rlMax = height[i]
            rl[i] = rlMax
        total = 0
        for i in range(len(height)):
            total += min(lr[i], rl[i]) - height[i]
        return total