class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        rowCheck = defaultdict(set) # r : set()
        colCheck = defaultdict(set) # c : set()
        squareCheck = defaultdict(set) # (r//3,c//3) : set

        for r in range(9):
            for c in range(9):
                n = board[r][c]
                if n == ".": continue 
                if (n in rowCheck[r] or
                    n in colCheck[c] or 
                    n in squareCheck[(r//3,c//3)]):
                    return False 
                rowCheck[r].add(n)
                colCheck[c].add(n)
                squareCheck[(r//3,c//3)].add(n) 
        return True 