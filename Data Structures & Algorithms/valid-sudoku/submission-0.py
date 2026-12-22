class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        n = len(board)
        rows = [set() for _ in range(n)]
        cols = [set() for _ in range(n)]
        boxes = [set() for _ in range(n)]

        for r in range(n):
            for c in range(n):
                val = board[r][c]

                if val == ".":
                    continue
                
                box_index = (r // 3) * 3+ (c // 3) 

                if val in rows[r]:
                    return False
                if val in cols[c]:
                    return False
                if val in boxes[box_index]:
                    return False
                
                rows[r].add(val)
                cols[c].add(val)
                boxes[box_index].add(val)
            
        return True