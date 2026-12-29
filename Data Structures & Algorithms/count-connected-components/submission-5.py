class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        parent = [0] * n
        rank = [1] * n
        for i in range(n):
            parent[i] = i

        
        def find(node):
            if parent[node] != node: 
                return find(parent[node])
            return node

        def union(node1, node2):
            if rank[node1] >= rank[node2]:
                parent[find(node2)] = find(node1)
                rank[find(node1)] += 1
            else:
                parent[find(node1)] = find(node2)
                rank[find(node2)] += 1
        

        for node1, node2 in edges:
            union(node1, node2)

        ans_set = set()
        for p in parent:
            ans_set.add(find(p))

        return len(ans_set)