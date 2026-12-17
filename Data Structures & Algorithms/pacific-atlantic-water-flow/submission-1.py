class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        """
        Pattern: Reverse Multi-Source DFS (Two Independent Visited Sets)

        Core Idea:
        - Instead of pouring water downhill from every cell to see if it reaches
          both oceans, start at the four ocean borders and climb EQUAL or UPHILL
          (>=) inward.
        - Track which coordinates each ocean can reach in two separate sets so
          we never overwrite `heights` and the two oceans never block each other.
        - Any coordinate present in BOTH sets can drain to both oceans.
        """
        res = []
        # Two separate "guestbook" sets holding reachable (row, col) tuples
        pac = set()  # Cells reachable from the Pacific edges (top row, left col)
        atl = set()  # Cells reachable from the Atlantic edges (bottom row, right col)

        # Single shared DFS helper; `visit` decides which ocean's set gets filled,
        # and `prev_h` is the "height baton" from the square we just stepped off of.
        def dfs(row, col, visit, prev_h):
            # Stop if:
            # 1. (row, col) is already recorded in this ocean's set (prevents
            #    infinite loops on equal-height flat pairs and duplicate work)
            # 2. Out of bounds on any of the four sides
            # 3. Current cell is strictly shorter than the previous cell
            #    (water couldn't roll uphill from here to the ocean)
            # Note: checking `visit` before bounds is safe because set lookup
            # never indexes into `heights`, and all bounds checks run before
            # `heights[row][col]` is accessed.
            if ((row, col) in visit or row < 0 or col < 0 or row == len(heights) or col == len(heights[0]) or heights[row][col] < prev_h):
                return

            # Record this cell in the current ocean's guestbook
            visit.add((row, col))

            # Explore all 4 neighbors (up, down, right, left).
            # Pass `heights[row][col]` (NOT `prev_h`) so each neighbor compares
            # against the square we are standing on right now.
            dfs(row - 1, col, visit, heights[row][col])
            dfs(row + 1, col, visit, heights[row][col])
            dfs(row, col + 1, visit, heights[row][col])
            dfs(row, col - 1, visit, heights[row][col])

        # --- Border Launch 1: Top Row (Pacific) & Bottom Row (Atlantic) ---
        # `row_item` walks across column indices: 0 .. len(heights[0]) - 1.
        # Pass each border cell's own height as the starter `prev_h` so the
        # first step is never blocked (0 also works since heights >= 0).
        for row_item in range(len(heights[0])):
            dfs(0, row_item, pac, heights[0][row_item])
            dfs(len(heights) - 1, row_item, atl, heights[len(heights) - 1][row_item])

        # --- Border Launch 2: Left Col (Pacific) & Right Col (Atlantic) ---
        # `col_item` walks down row indices: 0 .. len(heights) - 1.
        # Corner cells touching both oceans naturally get launched once per set.
        for col_item in range(len(heights)):
            dfs(col_item, 0, pac, heights[col_item][0])
            dfs(col_item, len(heights[0]) - 1, atl, heights[col_item][len(heights[0]) - 1])

        # --- Final Overlap Scan (Set Intersection) ---
        # Check every coordinate once both DFS passes finish; O(1) average lookup
        # per set. Append as a [row, col] list to match the required return type.
        for row in range(len(heights)):
            for col in range(len(heights[0])):
                if (row, col) in pac and (row, col) in atl:
                    res.append([row, col])

        return res