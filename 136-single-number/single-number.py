class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        seen = {}
        for ele in nums:
            if ele in seen:
                seen[ele] += 1
            else:
                seen[ele] = 1
        least = sorted(seen, key=seen.get, reverse=True)[-1]
        return least