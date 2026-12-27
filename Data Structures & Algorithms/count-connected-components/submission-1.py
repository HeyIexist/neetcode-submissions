class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        count = 0
        visited = set()
        adj = defaultdict(list)

        for node, edge in edges:
            adj[node].append(edge)
            adj[edge].append(node)

        def dfs(prev, cur):
            if cur in visited:
                return False
            visited.add(cur)

            for neigh in adj[cur]:
                if neigh not in visited and not dfs(cur, neigh):
                    return False
            return True

        for node in range(n):
            if node not in visited:
                count+=1
                dfs(-1,node)
        return count