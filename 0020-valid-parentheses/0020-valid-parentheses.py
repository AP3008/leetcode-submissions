class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        p = {
            "(":")",
            "{":"}",
            "[":"]",
        }
        for c in s:
            if c not in p:
                if not stack or stack.pop() != c: return False
            else:
                stack.append(p[c])
        return False if stack else True