class Solution:
    def replaceDigits(self, s: str) -> str:

        def shift(c,i):
            alphabet = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
            DtoA = { alphabet[i] : i for i in range(26) }
            return alphabet[DtoA[c]+i]  

        res = list()

        for i in range(0,len(s),2):
            res.append(s[i])
            if i + 1 < len(s):
                res.append(shift(s[i],int(s[i+1])))

        return "".join(res)
