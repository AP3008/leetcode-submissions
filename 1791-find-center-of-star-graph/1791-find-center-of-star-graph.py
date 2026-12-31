class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        # We just need to find the node with n-1 edges.
        # Not given n, so we have to traverse edges and keep track. 
        # We use a hm that counts the amount of edges, and the one at the end that has a value of n-1 is the center runs O(n)
        # A slightly optimized solution is knowing that every node we see in edges is a candidate so we keep a hm where for each graph 

        hm = {}
        for u, v in edges:
            hm[u] = hm.get(u,0)+1
            hm[v] = hm.get(v,0)+1
        n = len(hm)
        for k, v in hm.items():
            if v == n-1: return k 
                