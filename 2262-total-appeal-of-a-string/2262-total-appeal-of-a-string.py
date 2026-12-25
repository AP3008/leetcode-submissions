class Solution:
    def appealSum(self, s: str) -> int:
        # Not my solution 

        last = [0] * 26
        curr = ans = 0
        for i, ch in enumerate(s):
            c = ord(ch)-97
            curr += i + 1 - last[c]
            ans += curr
            last[c] = i + 1
        return ans