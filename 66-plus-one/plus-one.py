class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        integer = 0
        n = len(digits)
        for i in range(n):
            integer += digits[i] * (10**(n-i-1))
        integer += 1
        digits = [int(d) for d in str(integer)]
        return digits
        