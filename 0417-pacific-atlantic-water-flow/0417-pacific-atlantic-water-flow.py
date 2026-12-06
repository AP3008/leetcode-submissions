class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        # everything at edge we know we can reach an ocean. So the idea is to move inwards from each point. 
        # We keep track of this using two sets pac and atl. Where we put coordinates that can reach that ocean. If that coordinate is in both sets we can add it to our res
        # We need to include a pacSeen and atlSeen set that keeps track of the coordinates we have seen on a given DFS so we don't visit already seen elements. This gets passed into the DFS. 
        # We can use a DFS search from each edge that we are exploring if, the current height is greater than the previous height we can add it to our ocean set. This means in the DFS we need to pass in the max(prevHeight, currHeight) so we know that given this path there is a way to the ocean. This max search is actually unecessary because if we continue to explore this will always be the case. 

        ROW, COL = len(heights), len(heights[0])
        def dfs(r,c,seen,height,oceanSet):
            if (r < 0 or
                c < 0 or
                r >= ROW or
                c >= COL or
                (r,c) in seen or
                (r,c) in oceanSet or heights[r][c] < height): 
                return 
            oceanSet.add((r,c))
            height = max(height, heights[r][c])
            seen.add((r,c))
            dfs(r+1,c,seen,height,oceanSet)
            dfs(r-1,c,seen,height,oceanSet)
            dfs(r,c+1,seen,height,oceanSet)
            dfs(r,c-1,seen,height,oceanSet)
        
        # From the pacific ocean we can now explore 
        # That would be at heights[r][0] and heights[0][c]

        pac = set()
        for r in range(ROW):
            dfs(r,0,set(),heights[r][0],pac)
        
        for c in range(COL):
            dfs(0,c,set(),heights[0][c],pac)
        
        # from atlantic ocean we can now explore 
        # That would be heights[ROW-1][c] and heights[r][COL-1]

        atl = set()
        for r in range(ROW):
            dfs(r,COL-1,set(),heights[r][COL-1],atl)
        
        for c in range(COL):
            dfs(ROW-1,c,set(),heights[ROW-1][c],atl)
        
        # The intersection of the two sets 
        res = pac & atl

        return [[r,c] for r,c in res] 


