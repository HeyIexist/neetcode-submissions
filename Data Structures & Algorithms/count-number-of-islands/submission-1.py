class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        isLand = 0
        def backtrack(i, j):
            if i < 0 or j < 0 or i >= rows or j >= cols or grid[i][j] != '1':
                return

            grid[i][j] = '0'

            backtrack(i-1, j)
            backtrack(i+1, j)
            backtrack(i, j-1)
            backtrack(i, j+1)

        
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == '1':
                    isLand+=1
                    backtrack(r, c)

        return isLand