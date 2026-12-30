class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        # O(n) space
        # O(n) time

        # freq map, and just return the elements at index 1 


        ctr = Counter(arr)
        for c in arr:
            if ctr[c] == 1: k -= 1
            if k == 0: return c
        return "" 
