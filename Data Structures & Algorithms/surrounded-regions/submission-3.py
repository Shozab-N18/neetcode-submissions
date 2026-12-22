class Solution:
    def solve(self, board: List[List[str]]) -> None:
        directions = [(1,0),(0,1),(0,-1),(-1,0)]
        ROWS, COLS = len(board), len(board[0])
        
        def dfs(r, c):
            if (r < 0 or c < 0 or r >= ROWS or c >= COLS
                or board[r][c] != 'O'):
                return
            
            board[r][c] = "S"
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                dfs(nr, nc)
        
        for c in range(COLS):
            if board[0][c] == "O":
                dfs(0, c)
            if board[ROWS - 1][c] == "O":
                dfs(ROWS - 1, c)
        
        for r in range(ROWS):
            if board[r][0] == "O":
                dfs(r, 0)
            if board[r][COLS - 1] == "O":
                dfs(r, COLS - 1)
        
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == "O":
                    board[r][c] = "X"
                if board[r][c] == "S":
                    board[r][c] = "O"
            