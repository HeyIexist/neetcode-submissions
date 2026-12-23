class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        path = set()
        graphNode = defaultdict(list)

        for course, prereq in prerequisites:
            graphNode[course].append(prereq)

        def dfs(node):
            if node in path:
                return False
            path.add(node)

            while graphNode[node] != []:
                if not dfs(graphNode[node][-1]):
                    return False
                else:
                    graphNode[node].pop()

            path.remove(node)
            return True

        for course in range(numCourses):
            if not dfs(course):
                return False
        return True