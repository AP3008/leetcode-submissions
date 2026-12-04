class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        # two pointer, we look at the value, at i and n-i-1 if they match we return i, if they don't we increment i. When our right pointer passes i, we exit and return -1 

        n = len(s)-1
        i = 0
        r = n
        while i <= r:
            r = n - i
            if s[i] == s[r]: return i 
            i+=1 
        return -1 