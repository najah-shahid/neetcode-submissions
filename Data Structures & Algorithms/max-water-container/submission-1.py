class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        res = 0
        while left < right:
            maxWater = (right - left) * min(heights[left], heights[right])
            if res < maxWater:
                res = maxWater
            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1
        
        return res
            
        