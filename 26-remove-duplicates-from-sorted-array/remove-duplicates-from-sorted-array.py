class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        seen = list()
        k = 0
        for num in nums:
            if num  not in seen:
                seen.append(num)
        k = len(seen)

        for i in range(0,len(seen)):
            nums[i] = seen[i]


        return k

        