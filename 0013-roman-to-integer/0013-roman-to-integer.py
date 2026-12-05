class Solution:
    def romanToInt(self, s: str) -> int:
        rtoi = {
            "I" : 1,
            "V" : 5,
            "X" : 10,
            "L" : 50,
            "C" : 100,
            "D" : 500,
            "M" : 1000
        }
        s = list(s)
        res = 0
        while s:
            add = rtoi[s.pop()]
            if s and add > rtoi[s[-1]]:
                add -= rtoi[s.pop()]
            res += add
        return res 
            
