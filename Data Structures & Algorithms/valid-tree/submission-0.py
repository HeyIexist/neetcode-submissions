class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        visited = set()

        graph = defaultdict(list)

        for course, prereq in edges:
            graph[course].append(prereq)
            graph[prereq].append(course)

        def dfs(prev, cur):
            if cur in visited:
                return False
            visited.add(cur)
            for neigh in graph[cur]:
                if neigh != prev:
                    if not dfs(cur, neigh):
                        return False

            return True

        if not dfs(-1, 0):
            return False
        
        return n == len(visited)