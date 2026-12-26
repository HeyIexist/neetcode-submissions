class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        INF = 2147483647

        rows = len(grid)
        cols = len(grid[0])

        dirs = [[0, 1], [0, -1], [1, 0], [-1, 0]]

        q = deque()
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    q.append([r, c])

        while q:
            r, c = q.popleft()
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == INF:
                    if grid[r][c] == 0:
                        grid[nr][nc] = 1
                    else:
                        grid[nr][nc] = grid[r][c] + 1
                    q.append([nr,nc])