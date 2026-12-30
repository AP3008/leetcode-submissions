class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        # O(n) space
        # O(n) time

        ctr = Counter(arr)
        for c in arr:
            if ctr[c] == 1: k -= 1
            if k == 0: return c
        return "" 
