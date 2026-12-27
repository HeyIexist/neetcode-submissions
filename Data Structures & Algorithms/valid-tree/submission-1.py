class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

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
                if neigh != prev and not dfs(cur,neigh):
                    return False

            return True

        
        return dfs(-1, 0) and len(visited) == n
