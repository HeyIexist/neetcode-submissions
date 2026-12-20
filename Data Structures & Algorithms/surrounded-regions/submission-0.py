class Solution:
    def solve(self, board: List[List[str]]) -> None:
        dirs = {(0, 1), (0, -1), (1, 0), (-1, 0)}
        rows = len(board)
        cols = len(board[0])

        def dfs(r, c):
            if 0 <= r < rows and 0<= c < cols and board[r][c] == 'O':
                board[r][c] = 'T'
                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols:
                        dfs(nr, nc)

        for i in range(rows):
            dfs(i, 0)

        for j in range(cols):
            dfs(0, j)

        for i in range(rows-1, -1, -1):
            dfs(i, cols-1)

        for j in range(cols-1, -1, -1):
            dfs(rows-1, j)
        
        
        
        for r in range(rows):
            for j in range(cols):
                if board[r][j] == 'O':
                    board[r][j] = 'X'
                if board[r][j] == 'T':
                    board[r][j] = 'O'
        

                

                    