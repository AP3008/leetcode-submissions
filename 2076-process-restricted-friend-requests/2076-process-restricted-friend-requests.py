class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        # adj list from 0 -> n-1 
        # This is a basic graph problem. 
        # If someone is your friend then the people they are restricted with also becomes your restrictions. Order is important because it tells you who to give priority to with friends. 
        # To process each of these the least amount of times we can create a hasmap that maps to a hashset of restricted friends. Direct rejection would be if restriction is in the 
        # The idea is that we can perform a dfs on requests, and return a boolean as the output whether these people can be friends. We would need to perform a dfs on both values because an indirect rejection of u might not appear, while it may exist for v. If there are indirect rejections we need to add it to the original hashset so we can not do repeated work.
        # We start my mapping all basic restrictions.
        # For the DFS we have a hashset keeping track of the values we've visted to prevent cycles. 

        res = [] # boolean array processing requests. 
        adj = { i : (set(), set()) for i in range(n) } # Each person mapped to a tuple of set of restrictions and friends. 

        # Since the graph is not directed, we have to add to both. 
        for u, v in restrictions:
            adj[u][0].add(v)
            adj[v][0].add(u)
        
        # i: the value that we are exploring 
        # seen: A set of visted values on this DFS
        def dfs(i, seen):
            if i in seen:
                return

            seen.add(i)

            for j in adj[i][1]:
                dfs(j, seen)

        for i, j in requests:
            componentI = set()
            componentJ = set()

            dfs(i, componentI)

            # Already directly or indirectly friends
            if j in componentI:
                res.append(True)
                continue

            dfs(j, componentJ)

            valid = True

            for person in componentI:
                if adj[person][0] & componentJ:
                    valid = False
                    break

            if valid:
                adj[i][1].add(j)
                adj[j][1].add(i)

            res.append(valid)

        return res 
        
        



    
    