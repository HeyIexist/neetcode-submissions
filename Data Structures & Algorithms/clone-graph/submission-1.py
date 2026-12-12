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
        clonedict = {}

        def dfs(node):
            if node not in clonedict:
                cloneNode = Node()
                cloneNode.val = node.val
                clonedict[node] = cloneNode

                for n in node.neighbors:
                    cloneNode.neighbors.append(dfs(n))

            return clonedict[node]

        clone = dfs(node)
        return clone