from collections import defaultdict

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        #invalid if
        #row dupes
        #col dupes
        #or box dupes
        
        rows = defaultdict(set)
        cols= defaultdict(set)
        boxes = defaultdict(set)

        for r in range(9):
            for c in range(9):
                val = board[r][c]
                if val == ".":
                    continue
                elif val in rows[r]:
                    return False
                elif val in cols[c]:
                    return False
                elif val in boxes[(r//3,c//3)]:
                    return False
                rows[r].add(val)
                cols[c].add(val)
                boxes[(r//3,c//3)].add(val)
        return True




                

                

