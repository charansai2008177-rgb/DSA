class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)
        result = int((n*(n+1))/2)
        return (result-sum(nums))
        