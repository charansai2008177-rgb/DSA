class NumArray:

    def __init__(self, nums: list[int]):
        self.nums = nums
        

    def sumRange(self, left: int, right: int) -> int:
        pf  = [0]*len(self.nums)
        pf[0] = self.nums[0]
        for i in range(1,len(self.nums)):
            pf[i] = pf[i-1] + self.nums[i]
        if left!=0:
            sum = pf[right] - pf[left-1]
        else:
            sum = pf[right]
        return sum

        


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)