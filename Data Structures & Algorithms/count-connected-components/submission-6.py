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
            root1, root2 = find(node1), find(node2)
            if root1 == root2: return
            if rank[root1] >= rank[root2]:
                parent[root2] = root1
                rank[root1] += 1
            else:
                parent[root1] = root2
                rank[root2] += 1
        

        for node1, node2 in edges:
            union(node1, node2)

        ans_set = set()
        for p in parent:
            ans_set.add(find(p))

        return len(ans_set)