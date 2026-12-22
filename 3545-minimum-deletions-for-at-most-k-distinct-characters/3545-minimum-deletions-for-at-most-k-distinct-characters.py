class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        # The least deletions will come from the least frequent value, so we create a frequency list and iterate over it and add its occurences to the res variable which is keeping track of our deletions. 

        ctr = Counter(s)
        res = 0
        tally = len(ctr)

        if tally <= k: return res # If we already have less than k distinct chars we don't have to delete anything

        freq = [[] for _ in range(len(s)+1)] 
        for c in ctr:
            freq[ctr[c]].append(c)
        
        for i in range(len(freq)):
            for u in freq[i]:
                tally-=1
                res += i 
                if tally <= k: return res 
        return res 


            