"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node: return None

        graphMap = {}

        def dfs(node):
            if node in graphMap:
                return graphMap[node]
            else:
                clone = Node(node.val)
                graphMap[node] = clone
                for neigh in node.neighbors:
                    clone.neighbors.append(dfs(neigh))
                return clone

        return dfs(node)