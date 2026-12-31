class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:    
        # make the sorted word the key of the hashmap and return the values of the hashmap as answers. 

        hm = {} 
        for s in strs:
            tmp = "".join(sorted(s))
            if tmp not in hm:
                hm[tmp] = list()
            hm[tmp].append(s)
        return list(hm.values())