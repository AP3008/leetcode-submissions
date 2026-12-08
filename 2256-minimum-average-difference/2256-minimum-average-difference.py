class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        # This is a prefix sum and suffix sum problem. brute force is to try and make a prefix array and a suffix array O(2n) then divide ((prefix[i]+nums[i])//(i+1))-(suffix[i]) and store that in res[i]. Then return min(res). This is all linear time but could be too slow for 10^5. 

        res = [0] * len(nums)
        prefix = [0] * len(nums)
        suffix = [0] * len(nums)

        for i in range(1,len(nums)):
            prefix[i] = prefix[i-1]+nums[i-1]
        
        for i in range(len(nums)-2,-1,-1):
            suffix[i] = suffix[i+1] + nums[i+1]
        
        for i in range(len(nums)):
            left = (prefix[i]+nums[i])//(i+1)
            right = suffix[i]//(len(nums)-i-1) if i != len(nums)-1 else 0 
            res[i] = abs(left - right)
        return res.index(min(res))

        