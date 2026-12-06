class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        ROW,COL = len(grid), len(grid[0])
        res = 0
        # We mark islands as -1. 

        def dfs(r,c):
            if (r < 0 or
                c < 0 or
                c >= COL or 
                r >= ROW or 
                grid[r][c] != 1):
                    return 0 
            # This adds one to the area, and we search for more islands 
            # we need to mark this as seen though 
            grid[r][c] = -1
            return 1 + (dfs(r+1,c) + 
                        dfs(r-1,c) +
                        dfs(r,c+1) + 
                        dfs(r,c-1))
        
        for i in range(ROW):
            for j in range(COL):
                if grid[i][j] == 1:
                    res = max(res, dfs(i,j))
        return res 