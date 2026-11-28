class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        for i in range(0,len(nums)-1):
            for j in range(0,len(nums)-1-i):
                if(nums[j]>nums[j+1]):
                    nums[j],nums[j+1] = nums[j+1],nums[j]
        

        