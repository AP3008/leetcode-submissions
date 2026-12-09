class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        # Us a 2D dp table where dp[i][j] is the min sum to reach cell (i,j). For each cell we compute the min of the to and left neighbour plus the cell's value. 

        ROW, COL = len(grid), len(grid[0])
        dp = [[0] * COL for _ in range(ROW)]
        dp[0][0] = grid[0][0]
        # Since the dp has 1 extra element we can take the top and left safetly. if we add 1 to the top
        for i in range(1,ROW):
            dp[i][0] = dp[i-1][0] + grid[i][0]
        
        for j in range(1,COL):
            dp[0][j] = dp[0][j-1] + grid[0][j]

        for i in range(1,ROW):
            for j in range(1,COL):
                dp[i][j] = min(dp[i-1][j],dp[i][j-1]) + grid[i][j]  

        return dp[ROW-1][COL-1]