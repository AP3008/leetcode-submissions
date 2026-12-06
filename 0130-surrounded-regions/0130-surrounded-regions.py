class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        # The only ones that cannot be captured are ones connected to components that are connected to the edge of the board. So all of the O's that are connected to the end of the board we label T, Then if a node is labeled T we switch it to O and everything else becomes X. 
        ROW, COL = len(board), len(board[0])
    
        def dfs(r,c):
            if (r < 0 or 
                c < 0 or
                r >= ROW or
                c >= COL or
                board[r][c] != 'O'):
                return 
            board[r][c] = 'T'
            dfs(r+1,c)
            dfs(r-1,c)
            dfs(r,c+1)
            dfs(r,c-1)

        # Left and right walls
        for r in range(ROW):
            if board[r][0]:
                dfs(r,0)
            if board[r][COL-1]:
                dfs(r,COL-1)
        
        # Top and bottom, We won't double count corners because they would be labelled T's 
        for c in range(COL):
            if board[0][c]:
                dfs(0,c)
            if board[ROW-1][c]:
                dfs(ROW-1,c)
        
        for r in range(ROW):
            for c in range(COL):
                if board[r][c] == 'T':
                    board[r][c] = 'O'
                else:
                    board[r][c] = 'X'


