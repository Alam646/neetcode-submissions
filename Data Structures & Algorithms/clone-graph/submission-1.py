"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    """
    Problem:
        Given a reference of a node in a connected undirected graph, return a
        deep copy (clone) of the graph where every node and edge is newly
        allocated in memory.

    Pattern:
        Graph Traversal with Hash Map Memoization (`old_to_new` Twin Registry + DFS).

    Intuition:
        - Twin Registry (`old_to_new`): Maps each original `Node` object to its
          newly created `Node` clone. Because undirected edges go both ways,
          recording the clone before visiting neighbors prevents infinite loops
          and ensures back-edges connect to the already-created twin.
        - Recursive Builder (`dfs`): If `curr` is already in `old_to_new`,
          immediately return its existing clone. Otherwise, allocate a fresh
          `Node(curr.val)`, register it in `old_to_new`, recursively fetch or
          build the clone for every neighbor, and attach those clones to
          `copy.neighbors`.

    Complexity:
        - Time Complexity: O(V + E) — where `V` is the number of vertices (nodes)
          and `E` is the number of edges. Each node is cloned once and each edge
          is traversed once per endpoint.
        - Space Complexity: O(V) — `old_to_new` stores one entry per node, and the
          recursion stack reaches at most depth `V`.
    """

    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        # Edge case: an empty graph (`node` is None) has no nodes to clone
        if not node:
            return None

        # Map each original Node reference to its newly created cloned Node
        old_to_new = {}

        # curr: the original Node currently being cloned and wired up
        def dfs(curr):
            # Base case: if `curr` was already cloned, return its existing twin
            # to break cycles and avoid creating duplicate nodes
            if curr in old_to_new:
                return old_to_new[curr]

            # 1. Create: allocate a brand-new Node with the same integer value
            copy = Node(curr.val)

            # 2. Register: save the twin mapping BEFORE exploring neighbors so
            # back-edges find `copy` already waiting in `old_to_new`
            old_to_new[curr] = copy

            # 3. Wire neighbors: clone each connected neighbor and attach it
            for neighbor in curr.neighbors:
                copy_neigh = dfs(neighbor)
                copy.neighbors.append(copy_neigh)

            # Return the fully wired clone for `curr`
            return copy

        # Start cloning from the entry node and return its deep-copied twin
        return dfs(node)