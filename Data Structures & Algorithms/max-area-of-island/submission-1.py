class Solution:
    """
    Problem:
        Given an `m x n` 2D grid of `0`s (water) and `1`s (land), return the
        maximum area (number of connected `1` cells) of an island in `grid`.
        Return `0` if no island exists.

    Pattern:
        Graph Traversal on a 2D Grid (Sink-in-Place Counting DFS + Map Scanner).

    Intuition:
        - Map Scanner (Outer Loops): Sweeps every tile `(row, col)` across the
          grid. Whenever it spots untouched land (`1`), it triggers `dfs` to
          measure and erase that entire island, updating `maxcount` whenever a
          larger island is found.
        - Measuring Marker (`dfs`): Blacks out the current land square (`0`) so
          it is never counted twice, asks all 4 horizontal/vertical neighbors how
          many land squares they erased, and reports back `1` (for itself) plus
          the sum of all 4 directions.
        - Combined Gatekeeper: Returning `0` when out of bounds or on `0`
          handles grid edges, water, and already-visited land in a single check.

    Complexity:
        - Time Complexity: O(m * n) — where `m` is `len(grid)` and `n` is
          `len(grid[0])`. Each cell is visited once by the scanner and at most
          4 times by neighboring `dfs` calls before returning `0`.
        - Space Complexity: O(m * n) — worst-case recursion call stack depth if
          one continuous island covers the entire grid.
    """

    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        # Measuring marker: blacks out an island from (row, col) and returns its total area
        def dfs(row, col):
            # Stop and contribute 0 area if out of bounds, on water, or on already-erased land
            if (
                row < 0
                or col < 0
                or row >= len(grid)
                or col >= len(grid[0])
                or grid[row][col] == 0
            ):
                return 0

            # Permanently sink this land tile so it won't be double-counted
            grid[row][col] = 0

            # Count this tile (1) plus all connected land tiles in the 4 directions
            return 1 + (
                dfs(row - 1, col)
                + dfs(row + 1, col)
                + dfs(row, col + 1)
                + dfs(row, col - 1)
            )

        count = 0
        maxcount = 0

        # Map scanner: sweep every tile in the grid row by row
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                # Found untouched land -> measure its entire island and update the max record
                if grid[row][col] == 1:
                    count = dfs(row, col)
                    if count > maxcount:
                        maxcount = count

        return maxcount