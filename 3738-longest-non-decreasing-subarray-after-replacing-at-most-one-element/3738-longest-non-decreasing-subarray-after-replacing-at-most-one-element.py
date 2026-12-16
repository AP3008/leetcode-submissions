class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        prefix = [1] * len(nums)
        suffix = [1] * len(nums)

        # Non-decreasing subarray ending at i 
        for i in range(1, len(nums)):
            if nums[i] >= nums[i-1]:
                prefix[i] = prefix[i-1]+1
        # Non-decreasing subarray starting at i
        for i in range(len(nums)-2,-1,-1):
            if nums[i] <= nums[i+1]:
                suffix[i] = suffix[i+1]+1
        res = max(prefix)
        # Now we can consider replacing each element
        for i in range(len(nums)):
            left = prefix[i-1] if i > 0 else 0
            right = suffix[i+1] if i < len(nums)-1 else 0 

            res = max(res, left+1, right+1)

            if 0 < i < len(nums)-1 and nums[i-1] <= nums[i+1]:
                res = max(res, left+1+right)
        return res 