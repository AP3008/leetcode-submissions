class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        # since the first k words have to be in s, we can just concatenate a string t and check if it is in s. If it is not then we can return False, if it is we return True 

        t = ""
        i = 0
        while len(t) < len(s) and i < len(words):
            t += words[i]
            print(t)
            print(s[:len(t)])
            if s[:len(t)] != t: return False 
            i+=1
        return t == s 
