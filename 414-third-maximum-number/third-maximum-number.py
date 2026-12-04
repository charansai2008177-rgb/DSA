class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        distinct_arr = list(dict.fromkeys(nums))
        distinct_arr.sort()
        if  len(distinct_arr)==1:
            return distinct_arr[0]
        if len(distinct_arr)==2:
            return distinct_arr[1]
        return distinct_arr[-3] 
        