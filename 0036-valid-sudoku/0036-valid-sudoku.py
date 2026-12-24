class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        ROW, COL = 9, 9
        rowSet = defaultdict(set) # key : value => row : set(num @ this row)
        colSet = defaultdict(set) # key : value => col : set(num @ this col)
        squareSet = defaultdict(set) # key : value => (r//3,c//3) : set(num in this square)
        for r in range(ROW):
            for c in range(COL):
                if (board[r][c] == "."): continue 
                if (board[r][c] in rowSet[r] or 
                    board[r][c] in colSet[c] or 
                    board[r][c] in squareSet[(r//3,c//3)]):
                    return False
                rowSet[r].add(board[r][c])
                colSet[c].add(board[r][c])
                squareSet[(r//3,c//3)].add(board[r][c])
        return True 
