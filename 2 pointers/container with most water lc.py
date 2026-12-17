class Solution:
    def maxArea(self, height: list[int]) -> int:
        area = 0
        left = 0
        right = len(height)-1
        while left<right:
            ht = min(height[left], height[right])
            wd = right-left
            area = max(ht*wd, area)
            if height[left] < height[right]:
                left+=1
            else:
                right-=1
        return area


# upper bound optimization for early termination - still asymptotic worst case time complexity is O(n)
#calculate max height of total height once 
#then at any point inside while loop in 2 pointer solution, maximum area possible can be max_height*remaining_width

class Solution:
    def maxArea(self, height: list[int]) -> int:
        area = 0
        left = 0
        right = len(height)-1
        max_height = max(height)
        while left<right:
            ht = min(height[left], height[right])
            wd = right-left
            area = max(ht*wd, area)
            # upper bound early termination optimization - still worst case asymptotic tc is O(n)
            if max_height*wd <= area:
                return area
            if height[left] < height[right]:
                left+=1
            else:
                right-=1
        return area
        