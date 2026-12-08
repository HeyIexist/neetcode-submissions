class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows = len(board)
        cols = len(board[0])
        visited = set()

        def backtrack(i, j, w):
            if w >= len(word): return True
            if (
                i < 0
                or j < 0
                or i >= rows
                or j >= cols
                or board[i][j] != word[w]
                or (i, j) in visited
                
            ):
                return False

            visited.add((i, j))

            cur = (
                backtrack(i - 1, j, w + 1)
                or backtrack(i + 1, j, w + 1)
                or backtrack(i, j + 1, w + 1)
                or backtrack(i, j - 1, w + 1)
            )

            visited.remove((i, j))

            return cur

        for r in range(rows):
            for c in range(cols):
                if backtrack(r, c, 0):
                    return True
        return False
