class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # So we always multiply 10**5 but what changes is whether it is negative or not. 
        # We can take every number multiply it and have a candidate for our min value seen. So that at the end the smallest value seen (abs) is divided off at the end. 
        # We can greedily take three elements and 10**5 always contributes. 
        # We can mutate the array so that it is just the absolute values 

        nums = sorted([abs(x) for x in nums])

        res = 1 
        # we just take the 2 largest numbers and multiply the res by 10**5
        for i in range(len(nums)-1,len(nums)-3,-1):
            res *= nums[i]
        return res * 10**5

