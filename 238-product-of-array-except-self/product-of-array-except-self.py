class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)

        prefix = [0]*n
        prefix[0] = nums[0]
        for i in range(1,n):
            prefix[i] = prefix[i-1]*nums[i]

        nums.reverse()

        suffix = [0]*n
        suffix[0] = nums[0]
        for i in range(1,n):
            suffix[i] = suffix[i-1]*nums[i]
        suffix.reverse()
        nums.reverse()
        if(n!=1 and n!=2):
            result = [0]*n
            result[0] = suffix[1]
            result[n-1] = prefix[n-2]

            for i in range(1,n-1):
                result[i] = prefix[i-1]*suffix[i+1]
        if n==1:
            return [0]
        if n==2:
            result = nums[::-1]
            return result


        return result
        





        
        