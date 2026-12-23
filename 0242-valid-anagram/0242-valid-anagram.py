class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False
        ana = {}
        for c in s:
            ana[c] = ana.get(c,0)+1
        
        for c in t:
            if c not in ana: return False
            ana[c] -= 1
            if ana[c] <= 0:
                del ana[c]
        
        return not ana