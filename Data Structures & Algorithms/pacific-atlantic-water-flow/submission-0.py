class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        pacific = set()
        atlantic = set()
        rows = len(heights)
        cols = len(heights[0])

        

        dirs =[[0, -1], [0, 1], [1, 0], [-1, 0]]

        

        def dfs(i, j, reachable):

            if (i, j) in reachable:
                return
            
            reachable.add((i, j))

            for dr, dc in dirs:
                nr, nc = i+dr, j+dc

                if 0<= nr < rows and 0<= nc < cols and heights[nr][nc] >= heights[i][j]:
                    dfs(nr, nc, reachable)

        for i in range(rows):
            dfs(i, 0, pacific)

        for j in range(cols):
            dfs(0, j, pacific)


        for r in range(rows-1, -1, -1):
            dfs(r, cols-1, atlantic)
            
        for c in range(cols-1, -1, -1):
            dfs(rows-1, c, atlantic)

        return [x for x in pacific & atlantic]
            
    

            