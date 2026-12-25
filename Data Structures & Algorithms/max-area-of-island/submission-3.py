class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        res = 0
        rows, cols = len(grid), len(grid[0])

        def dfs(r, c):
            nonlocal area
            if 0 <= r < rows and 0 <= c < cols and grid[r][c] == 1:
                area += 1
                grid[r][c] = 0
                dfs(r+1, c)
                dfs(r-1, c)
                dfs(r, c-1)
                dfs(r, c+1)

        for i in range(rows):
            for j in range(cols):
                area = 0
                if grid[i][j] == 1:
                    dfs(i, j)
                    res = max(area, res)

        return res
