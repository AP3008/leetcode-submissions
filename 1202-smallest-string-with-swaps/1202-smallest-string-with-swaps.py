class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        # We can't just simply compare the swaps as they come in order, we might need to make an adjacency list, from the pairs, to see which positions we can put each letter at. We want to also perform a union on the set of places we can move. Since we can't quite figure out the optimal order, what we do is see the furthest down a letter can possibly move by some combination and check if it can go there. 

        adj = { i : set() for i in range(len(s)) } # index : set() of indexes we can reach.
        for p, q in pairs: # graph is undirected. 
            adj[p].add(q)
            adj[q].add(p)
        
        s = list(s)
        visited = set()
        for i in range(len(s)):
            if i in visited: continue 
            comp = []
            stack = [i]
            visited.add(i)

            while stack:
                curr = stack.pop()
                comp.append(curr)
                for nei in adj[curr]:
                    if nei not in visited:
                        visited.add(nei)
                        stack.append(nei)
            comp.sort()
            chars = sorted(s[j] for j in comp)

            for j, c in zip(comp, chars):
                s[j] = c
        return "".join(s)