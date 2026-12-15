class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        minute = 0
        rows = len(grid)
        cols = len(grid[0])
        q = deque()
        dirs = [[0, 1], [0, -1], [-1, 0], [1, 0]]
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 2:
                    q.append([i, j])


        while q:
            rotted = False
            for _ in range(len(q)):
                r, c = q.popleft()
                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0<= nc < cols and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        q.append([nr, nc])
                        rotted = True
            if rotted: minute +=1

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    return -1

        return minute
