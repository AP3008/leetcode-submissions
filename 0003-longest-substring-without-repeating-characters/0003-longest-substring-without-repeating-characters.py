class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:  
        if not s: return 0 
        res = 1 
        for i in range(0,len(s)):
            l = r = i 
            seen = set()
            while r < len(s) and s[r] not in seen:
                seen.add(s[r])
                res = max(res, r-l+1)
                r+=1 
        
        return res 
