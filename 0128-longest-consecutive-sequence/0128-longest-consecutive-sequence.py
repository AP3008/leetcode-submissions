class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        # Since it runs in O(n) we cannot sort it. 
        # We can make nums a set so we can have lookup in O(1) time. 
        # We want to find the start of the longest path, so we find the first value where nums[i]-1 isn't in nums. 
        # Once we have found a value that satisfies that we want to now check if the next value is in nums. 
        # We keep on checking until it becomes false, and the length of this will be the difference between x = nums[i], and y = nums[i]+n = nums[j] (*which is in nums). 
        # We compare that to the best length we had seen and once the loop is complete we return the longest length 

        nums = set(nums)
        res = 0 
        for n in nums:
            if n-1 not in nums:
                length = n+1
                while length in nums:
                    length+=1 
                res = max(res, length-n)
        return res 