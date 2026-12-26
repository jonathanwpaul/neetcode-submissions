class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        # check rows
        for i in range(0,9):
            subset = set()
            for n in board[i]:
                if n in subset and n != ".":
                    return False
                subset.add(n)
    
        # check cols
        for i in range(0,9):
            subset = set()
            for r in board:
                if r[i] in subset and r[i] != ".":
                    return False
                subset.add(r[i])
    
        # check subboxes
        start_row, start_col = (0, 0)
        while start_row < 9:
            subset = set()
            for i in range(0,3):
                for j in range(0,3):
                    value = board[start_row + i][start_col + j]
                    if value in subset and value != ".":
                        return False
                    subset.add(value)
            
            start_col += 3
            if start_col >= 9:
                start_col = 0
                start_row += 3
            
        
        return True
