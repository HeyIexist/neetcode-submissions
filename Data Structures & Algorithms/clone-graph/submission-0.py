"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node: return None

        hmap = {}

        def dfs(cur):
            if cur in hmap: return hmap[cur]
            node = Node()
            node.val = cur.val
            hmap[cur] = node
            for i in range(len(cur.neighbors)):
                node.neighbors.append(dfs(cur.neighbors[i]))
            return node
            
        cloneNode = dfs(node)
        return cloneNode

            