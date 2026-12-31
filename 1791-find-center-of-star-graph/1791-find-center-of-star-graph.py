class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        # We just need to find the node with n-1 edges.
        # Not given n, so we have to traverse edges and keep track. 
        # We use a hm that counts the amount of edges, and the one at the end that has a value of n-1 is the center runs O(n)

        hm = {}
        for u, v in edges:
            hm[u] = hm.get(u,0)+1
            hm[v] = hm.get(v,0)+1
        n = len(hm)
        for k, v in hm.items():
            if v == n-1: return k 
        
        # Smarter solution is to use the fact that since the star node is going to be connected with every node you can just check the first element and whether it is in the second node. Since the graph is undirected you have to check both [u,v] in edges[0] are in the second edge, which ever is we can call that one the star. 
        
        # ex. 
        # first, second = edges[0], edges[1]
        # return first[0] if first[0] in second else first[1]
                