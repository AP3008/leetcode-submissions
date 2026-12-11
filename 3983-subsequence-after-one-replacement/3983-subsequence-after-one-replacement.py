class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        if len(s) > len(t): return False

        n,m = len(s), len(t)

        if not n: return True 
        l = [-1] * n
        r = [-1] * n

        p = 0
        for i in range(n):
            while p < m and t[p] != s[i]:
                p+=1
            if p == m:
                break 
            l[i] = p
            p+=1
        if l[-1] != -1: return True
        p = m - 1
        for i in range(n-1,-1,-1):
            while p >= 0 and t[p] != s[i]:
                p-=1
            if p < 0:
                break 
            r[i] = p
            p -= 1
        for i in range(n):
            if (i==0 or l[i-1]!=-1) and (i==n-1 or r[i+1]!=-1):
                L = -1 if i == 0 else l[i-1]
                R = m if i == n-1 else r[i+1]
                if L + 1 < R: return True 
        return False 
        