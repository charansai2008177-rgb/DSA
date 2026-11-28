class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        i = 0
        count = 0
        for j in range(len(nums)):
            if nums[j]!=val:
                nums[j],nums[i] = nums[i],nums[j] 
                i = i+1
                count += 1
        return count

        