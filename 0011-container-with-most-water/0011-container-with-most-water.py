class Solution:
    def maxArea(self, height: list[int]) -> int:
        max_area = 0
        
        r = len(height) - 1
        l = 0
        while l<r:
            w = r - l
            ht = min(height[r],height[l])
            area = w * ht
            max_area = max(area, max_area)
            if height[l]<height[r]:
                l+=1
            else:
                r-=1
            
           
            


        return max_area
                
            