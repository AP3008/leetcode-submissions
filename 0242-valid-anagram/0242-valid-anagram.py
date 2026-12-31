class Solution:
    def isAnagram(self, s: str, t: str) -> bool:    
        need = Counter(s)

        for c in t:
            if c not in need: return False
            need[c]-=1
            if need[c] == 0:
                del need[c]
        
        return not need