class Solution:
    def solve(self, board: List[List[str]]) -> None:
        directions = [(1,0),(0,1),(0,-1),(-1,0)]
        ROWS, COLS = len(board), len(board[0])

        q = deque()

        def isValid(r,c):
            return (r >= 0 and c >= 0 and
            r < ROWS and c < COLS)

        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == 'O':
                    q.append((r,c))
        
        while q:
            for _ in range(len(q)):
                r, c = q.popleft()

                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    isBoundary = (nr == 0 or nr == ROWS - 1 
                    or nc == 0 or nc == COLS - 1)
                    if isValid(nr, nc) and not isBoundary and board[nr][nc] == 'O':
                        q.append((nr, nc))
                        board[nr][nc] = 'X'
                    