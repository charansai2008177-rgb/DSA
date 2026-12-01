class Solution:
    def reverse(self, x: int) -> int:
        org = x
        x = str(abs(x))
        result = ""
        for i in range(1, len(x) + 1):
            result += x[-i]
        
        limit = "2147483647" if org >= 0 else "2147483648"
        
        if len(result) == 10 and result > limit:
            return 0
            
        result = int(result)
        
        if org >= 0:
            return result
        else:
            return -result
