# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        # Think of sorted array of true and false, we need to find first true. 
        # Bin search 
        # Shrink reason:
            # if m is false, we know everythinf before it is clear so we increment l=m+1 
            # if m is true everything after is bad, so we r=m-1
            # We save candidates until we close in on one value. 
        l, r = 0, n
        res = 0 
        while l <= r:
            m = l+(r-l)//2 
            if isBadVersion(m): 
                res = m
                r = m-1
            else:
                l = m+1 
        return res 
