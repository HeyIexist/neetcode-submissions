class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        path = set()

        graph = defaultdict(list)

        for course, prereq in prerequisites:
            graph[course].append(prereq)

        def dfs(node):
            if node in path:
                return False
            path.add(node)

            for course in graph[node]:
                if not dfs(course):
                    return False
                # else:
                #     graph[course] = []

            path.remove(node)
            graph[node] = []
            return True

        for course in range(numCourses):
            if not dfs(course):
                return False

        return True