class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        # use prefix and suffix array. 

        n = len(nums)
        prefix = [1] * n
        suffix = [1] * n
        res = [1] * n

        for i in range(1,n): 
            prefix[i] = prefix[i-1]*nums[i-1]
        
        for i in range(len(nums)-2,-1,-1):
            suffix[i] = suffix[i+1]*nums[i+1]
        
        for i in range(len(nums)):
            res[i] = prefix[i] * suffix[i]
        
        return res

        