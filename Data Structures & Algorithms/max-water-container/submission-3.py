class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # brute force approach would be to try one bar with every other bar. 
        # save the maximum area.
        # nested loops.
        # how to calcualte area when two bars are given , we know their
        # position which is the index, then their height which is the value 
        # at that index
        max_area = 0
        left = 0
        right = len(heights)-1
        while left < right:
            area  = min(heights[left],heights[right]) * (right-left)
            max_area = max(area,max_area)

            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1
        
        return max_area


