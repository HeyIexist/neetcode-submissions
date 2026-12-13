class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        land = 2147483647
        rows = len(grid)
        cols = len(grid[0])
        
        q = deque()
        traverse = [[0, 1], [0, -1], [1, 0], [-1, 0]]
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 0:
                    q.append([i, j])
        while q:
            r, c = q.popleft()
            for dr, dc in traverse:
                nr = dr + r
                nc = dc + c
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == land:
                    grid[nr][nc] = grid[r][c] + 1
                    q.append([nr, nc])

        
