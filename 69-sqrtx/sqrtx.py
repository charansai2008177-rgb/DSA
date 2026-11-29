import math
class Solution:
    def mySqrt(self, x: int) -> int:
        if x==0 or x==1:
            return x
        low = 0
        high = x//2
        while low<=high:
            mid = (low+high)//2
            square = mid*mid
            if x==square:
                return mid
            elif x>square:
                result = mid
                low = mid+1
            else:
                high = mid-1
        return result
            
        
        