class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        rowHash = collections.defaultdict(set)
        colHash = collections.defaultdict(set)
        subgridHash = collections.defaultdict(set)

        for i in range(9):
            for j in range(9):
                curr = board[i][j]
                if curr == ".":
                    continue

                if (curr in rowHash[i] or
                    curr in colHash[j] or
                    curr in subgridHash[(i//3, j//3)]):
                    return False
                
                rowHash[i].add(curr)
                colHash[j].add(curr)
                subgridHash[(i//3,j//3)].add(curr)

        return True
