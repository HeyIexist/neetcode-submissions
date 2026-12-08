class Solution:
    
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        
        res = 0
        def backtrack(i, j):
            if i < 0 or j < 0 or i >= rows or j >= cols or grid[i][j] != 1:
                return

            nonlocal area 
            area += 1
            grid[i][j] = 0
            backtrack(i-1, j)
            backtrack(i+1, j)
            backtrack(i, j-1)
            backtrack(i, j+1)

        
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    area = 0
                    backtrack(r, c)
                    res = max(area, res)

        return res