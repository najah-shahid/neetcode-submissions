"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node == None:
            return None
        graph_hash = {}
        def clone(node):
            graph_hash[node.val] = Node(val=node.val)
            neighborsCopy = []
            for ngbr in node.neighbors:
                if graph_hash.get(ngbr.val):
                    neighborsCopy.append(graph_hash[ngbr.val])
                else:
                    neighborsCopy.append(clone(ngbr))
            graph_hash[node.val].neighbors = neighborsCopy
            return graph_hash[node.val]
        
        return clone(node)


        