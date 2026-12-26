class Solution:
    def trap(self, height: List[int]) -> int:
        res = 0 

        l, r = 0, len(height) - 1
        leftMax = []
        rightMax = []

        max_height = float('-inf')

        for i in range(len(height)):
            max_height = max(max_height, int(height[i]))
            leftMax.append(max_height)

        max_height = float('-inf')

        for i in range((len(height) - 1), -1, -1):
            max_height = max(max_height, int(height[i]))
            rightMax.append(max_height)
        rightMax.reverse()

        for i in range(len(height)):
            res += min(leftMax[i], rightMax[i]) - int(height[i])
        
        return res
        
