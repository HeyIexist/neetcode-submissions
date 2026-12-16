class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        fresh = 0
        q = deque()
        minute = 0
        dirs = [[0, 1], [0, -1], [1, 0], [-1, 0]]
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    fresh += 1
                if grid[i][j] == 2:
                    q.append([i, j])
        while q:
            rotten_this_iteration = False
            for _ in range(len(q)):
                r, c = q.popleft()
                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0<= nc < cols and grid[nr][nc] == 1:
                        fresh -= 1
                        q.append([nr, nc])
                        grid[nr][nc] = 2
                        rotten_this_iteration = True

            if rotten_this_iteration:
                minute += 1


        if fresh == 0: return minute
        else: return -1