class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        parent = [0] * n
        rank = [1] * n
        for i in range(n):
            parent[i] = i

        
        def find(node):
            res = parent[node]
            while res != parent[res]:
                res = parent[parent[res]]
                res = parent[res]
            return res

        def union(node1, node2):
            root1, root2 = find(node1), find(node2)
            if root1 == root2: 
                return 0
            if rank[root1] >= rank[root2]:
                parent[root2] = root1
                rank[root1] += rank[root2]
            else:
                parent[root1] = root2
                rank[root2] += rank[root1]
            return 1
            
        

        for node1, node2 in edges:
            n -= union(node1, node2)

        

        return n