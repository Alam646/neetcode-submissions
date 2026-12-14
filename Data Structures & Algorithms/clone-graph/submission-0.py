"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        
        old_to_new = {}

        def dfs(curr):
            if curr in old_to_new:
                return old_to_new[curr]
            

            copy = Node(curr.val)
            old_to_new[curr] = copy

            for neighbor in curr.neighbors:
                copy_neigh = dfs(neighbor)
                copy.neighbors.append(copy_neigh)

            return copy

 
        return dfs(node)
