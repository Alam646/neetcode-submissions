class Solution:
    """
    Problem:
        Given an m x n 2D grid containing water cells (-1), treasure chests (0),
        and traversable land cells (INF = 2147483647), fill each reachable land
        cell in-place with the distance to its nearest treasure chest.

    Pattern:
        Multi-Source Breadth-First Search (Queue-Driven Level Expansion).

    Intuition:
- Simultaneous Starting Sources: Scanning the grid first and loading every
          treasure chest (`0`) into `treasure` before expanding ensures all
          distance waves spread outward in lockstep.
- Built-In Visited Check (`INF`): Checking `grid[new_row][new_col] == 2147483647`
          skips water walls (`-1`), chests (`0`), and any land cell already
          reached by an earlier, closer wave.
- Stamp -> Enqueue: The first wave to reach an `INF` cell is guaranteed to
          be the shortest path, so we immediately write `grid[row][col] + 1`
          and append `(new_row, new_col)` to propagate the next ring.

    Complexity:
- Time Complexity: O(m * n) — where m is the number of rows and n is the
          number of columns. The initial scan visits every cell once, and each
          reachable land cell is enqueued and popped from `treasure` at most once.
- Space Complexity: O(m * n) — auxiliary space for the `treasure` deque,
          which in the worst case (a grid full of treasure chests or a wide
          wavefront) holds up to O(m * n) coordinate tuples.
    """

    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        # FIFO queue storing (row, col) coordinates waiting to expand outward
        treasure = collections.deque()

        # Pass 1: collect every treasure chest (0) as a simultaneous BFS source
        for row in range(len(grid)):
            for col in range(len(grid[row])):
                if grid[row][col] == 0:
                    treasure.append((row, col))

        # Four cardinal movement offsets: down, up, right, left
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        # Pass 2: expand outward one distance ring at a time
        while treasure:
            # Pop the oldest cell from the front of the queue
            row, col = treasure.popleft()

            # Check all four adjacent neighbors
            for dr, dc in directions:
                new_row, new_col = row + dr, col + dc

                # Only stamp and enqueue in-bounds land cells still holding INF
                if (
                    0 <= new_row < len(grid)
                    and 0 <= new_col < len(grid[0])
                    and grid[new_row][new_col] == 2147483647
                ):
                    # 1. Stamp: shortest distance is current cell's distance + 1
                    grid[new_row][new_col] = grid[row][col] + 1

                    # 2. Enqueue: add neighbor to the back to spread the next ring
                    treasure.append((new_row, new_col))