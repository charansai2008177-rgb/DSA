class Solution:
    def majorityElement(self, nums: list[int]) -> int:
       
        if len(nums)==0:
            return None
        if len(nums)==1:
            return nums[0]
        freq = len(nums)//2
        seen = {}
        for ele in nums:
            if ele in seen:
                seen[ele] += 1
            else:
                seen[ele] = 1
        for key in seen.keys():
            if seen[key] > freq:
                return key
        