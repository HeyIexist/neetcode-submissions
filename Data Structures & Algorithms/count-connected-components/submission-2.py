class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        count = 0
        visited = set()

        adj = defaultdict(list)
        
        for node1, node2, in edges:
            adj[node1].append(node2)
            adj[node2].append(node1)

        
        def dfs(pre, cur):
            if cur in visited:
                return
            visited.add(cur)

            for neigh in adj[cur]:
                if neigh not in visited:
                    dfs(cur, neigh)


        for n in range(n):
            if n not in visited:
                count+=1
            dfs(-1, n)
        return count