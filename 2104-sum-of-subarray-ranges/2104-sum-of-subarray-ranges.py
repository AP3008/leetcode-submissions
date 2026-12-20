class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        # We want to take unique indexes because for same value indexes the result will always be 0, so adding it to the sum makes no difference. 
        # We want to take the candidates for the largest and smallest values for each sub array that we look at. As for the subarrays we loop through every value and to the end of the array. this is O(n^2) 
        res = 0
        for l, first in enumerate(nums):
            lo = hi = first
            for r in range(l+1, len(nums)):
                lo = min(lo, nums[r])
                hi = max(hi, nums[r])
                res += hi - lo
        return res 