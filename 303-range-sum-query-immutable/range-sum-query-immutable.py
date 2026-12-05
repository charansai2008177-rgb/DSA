class NumArray:

    def __init__(self, nums: list[int]):
        self.nums = nums
        self.pf  = [0]*len(self.nums)
        self.pf[0] = self.nums[0]
        for i in range(1,len(self.nums)):
            self.pf[i] = self.pf[i-1] + self.nums[i]
        

    def sumRange(self, left: int, right: int) -> int:
        if left!=0:
            sums = self.pf[right] - self.pf[left-1]
        else:
            sums = self.pf[right]
        return sums

        


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)