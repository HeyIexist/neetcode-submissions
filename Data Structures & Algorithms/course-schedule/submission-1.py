class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        visited = set()

        graphMap = defaultdict(list)

        for prereq in prerequisites:
            graphMap[prereq[0]].append(prereq[1])
        
        def dfs(node, path):
            if node in path: return False

            path.add(node)

            while len(graphMap[node]) != 0:
                if dfs(graphMap[node][-1], path):
                    graphMap[node].pop()
                else: return False

            path.remove(node)
            return True   
           
        for course in range(numCourses):
            if not dfs(course, set()):
                return False
        return True
            