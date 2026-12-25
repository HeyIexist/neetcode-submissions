class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        res = []
        path = set()
        visited = set()

        graph = defaultdict(list)

        for course, prereq in prerequisites:
            graph[course].append(prereq)

        def dfs(node):
            if node in path:
                return False
            if node in visited:
                return True
            path.add(node)

            for course in graph[node]:
                if not dfs(course):
                    return False

            path.remove(node)
            visited.add(node)
            res.append(node)
            graph[node] = []
            return True

        for course in range(numCourses):
            if not dfs(course):
                return []

        return res