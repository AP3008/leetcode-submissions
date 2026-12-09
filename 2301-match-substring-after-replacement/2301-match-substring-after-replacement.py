class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        # Can we find sub in s by using mappings. If so we return True otherwise we return false. 5000 cases so solution isn't too efficient. 
        # Do we want to check if sub is in s immediatley?
        # We can iterate in s till we find either the first letter or sub or end[i] == s[i]. This means that some transformation will get us the some possible formation in 

        # Super brute force idea, we iterate through all of the changes, and try to find the if that sub is in replacements. This really doesn't work there are too many possible combinations. We could skip on the new that don't belong to s.  

        #old, new = zip(*mappings)
        m = defaultdict(set)
        for o, n in mappings:
            m[o].add(n)

        for i in range(len(s)):
            if s[i] == sub[0] or s[i] in m.get(sub[0], set()):
                # We know that a possbile substring can be formed. 
                # If the length of sub cannot fit we return false. 
                if i+len(sub)-1 >= len(s): return False 
                subP = 1 
                r = i+1 
                while r < len(s) and subP < len(sub) and (sub[subP] == s[r] or s[r] in m.get(sub[subP],set())):
                    subP += 1
                    r += 1
                if subP == len(sub): return True
        return False  
                





        