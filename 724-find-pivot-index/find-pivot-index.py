class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        pivot = -1
        n = len(nums)-1
        prefix = [0]*len(nums)
        prefix[0] = nums[0]
        for i in range(1,len(nums)):
            prefix[i] = prefix[i-1] + nums[i]
        
        for i in range(0,len(nums)):
            if i!=0:
                if prefix[n]-prefix[i] == prefix[i-1]:
                    pivot = i
                    break
            else:
                if prefix[n]-prefix[i] == 0:
                    pivot = i
                    break

        return pivot





        