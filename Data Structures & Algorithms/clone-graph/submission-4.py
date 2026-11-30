"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return
        root = node
        old_to_new = {}
        self.clone(old_to_new, root)

        for node in old_to_new:
            new_node = old_to_new[node]
            for neighbor in node.neighbors:
                new_node.neighbors.append(old_to_new[neighbor])
        
        return old_to_new[root]

    def clone(self, old_to_new, node):
        old_to_new[node] = Node(node.val)

        for neighbor in node.neighbors:
            if neighbor not in old_to_new:
                self.clone(old_to_new, neighbor)
            

