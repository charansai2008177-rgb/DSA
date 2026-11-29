class Solution:
    def addBinary(self, a: str, b: str) -> str:
        result = 0
        for i in range(len(a)):
            result += int(a[i])*(2**(len(a)-1-i))
        for i in range(len(b)):
            result += int(b[i])*(2**(len(b)-1-i))
        binary_str = format(result, "b")
        return binary_str

        
        


       
        