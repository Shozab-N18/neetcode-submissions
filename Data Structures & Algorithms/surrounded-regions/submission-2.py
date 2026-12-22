class Solution:
    def solve(self, board: List[List[str]]) -> None:
        directions = [(1,0),(0,1),(0,-1),(-1,0)]
        ROWS, COLS = len(board), len(board[0])

        q = deque()

        for r in range(ROWS):
            for c in range(COLS):
                if (r == 0 or c == 0 or r == ROWS - 1 or
                    c == COLS - 1) and board[r][c] == 'O':
                    q.append((r,c))
        
        while q:
            for _ in range(len(q)):
                r, c = q.popleft()
                if board[r][c] == "O":
                    board[r][c] = "S" # Safe (Not removed)
                    for dr, dc in directions:
                        nr, nc = r + dr, c + dc
                        if 0 <= nr < ROWS and 0 <= nc < COLS and board[nr][nc] == 'O':
                            q.append((nr, nc))
        
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == "O":
                    board[r][c] = "X"
                elif board[r][c] == "S":
                    board[r][c] = "O"
                    