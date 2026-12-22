class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        path = set()
        graphMap = defaultdict(list)

        for prereq in prerequisites:
            graphMap[prereq[0]].append(prereq[1])
        
        def dfs(node):
            if node in path: return False

            path.add(node)

            while graphMap[node] != []:
                if dfs(graphMap[node][-1]):
                    graphMap[node].pop()
                else: return False

            path.remove(node)
            return True   
           
        for course in range(numCourses):
            if not dfs(course):
                return False
        return True
            