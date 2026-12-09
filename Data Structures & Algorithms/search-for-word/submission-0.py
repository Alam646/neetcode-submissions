class Solution:
    """
    Problem:
        Given an m x n grid of characters `board` and a string `word`, return True
        if `word` can be constructed from sequentially adjacent (horizontally or
        vertically neighboring) cells without reusing any cell.

    Pattern:
        2D Grid Backtracking (In-Place State Marking with Short-Circuit DFS).

    Intuition:
        - Multi-Source Start: Since `word[0]` can appear anywhere on the grid,
          nested loops launch `dfs(0, r, c)` from every cell as a candidate start.
        - Gatekeeper Base Cases: Checks `i == len(word)` first to confirm all
          characters matched, then checks grid bounds before comparing
          `board[r][c]` against `word[i]` to avoid IndexError or negative wrap-around.
        - In-Place Visit Tracking: Temporarily replaces `board[r][c]` with `'#'`
          during exploration so the active path cannot step back onto a used cell,
          then restores `word[i]` when unwinding so other paths can still use it.
        - Short-Circuiting 4-Way Search: Chains all four cardinal neighbors with
          `or` so Python stops exploring as soon as one valid path succeeds.

    Complexity:
        - Time Complexity: O(m * 4^n) — where m is the total number of cells in
          `board` and n is `len(word)`. Each starting cell can branch in up to 4
          directions up to depth n (tightened to 3 directions after step 1 since
          the parent cell is marked `'#'`).
        - Space Complexity: O(n) — auxiliary space for the recursion call stack,
          which reaches at most depth `len(word)` (mutating `board` in-place
          avoids O(m) extra space for a visited set).
    """

    def exist(self, board: List[List[str]], word: str) -> bool:
        # i: index of the current character in `word` we are trying to match
        # r, c: current row and column coordinates on `board`
        def dfs(i, r, c):
            # Winning base case: checked BEFORE boundary checks so that stepping
            # off the grid after matching the final character still returns True.
            if i == len(word):
                return True

            # Failure gatekeeper: reject out-of-bounds steps first (left-to-right
            # `or` short-circuiting prevents IndexError), then reject cells that
            # either don't match `word[i]` or are already marked '#' on this path.
            if (
                r < 0
                or c < 0
                or r >= len(board)
                or c >= len(board[0])
                or board[r][c] != word[i]
            ):
                return False

            # 1. Choose: mark the current cell as visited in-place so recursive
            #    neighbors cannot bounce back and reuse this tile
            board[r][c] = "#"

            # 2. Explore: check all 4 orthogonal directions (down, right, up, left)
            #    for the next character `i + 1`. Python short-circuits `or` and
            #    stops immediately as soon as any branch returns True.
            boolvar = (
                dfs(i + 1, r + 1, c)
                or dfs(i + 1, r, c + 1)
                or dfs(i + 1, r - 1, c)
                or dfs(i + 1, r, c - 1)
            )

            # 3. Backtrack: restore the original character (which we know equals
            #    `word[i]` since it passed the check above) before unwinding
            board[r][c] = word[i]

            return boolvar

        # Scan every cell on the board as a potential starting point for `word[0]`
        for r in range(len(board)):
            for c in range(len(board[r])):
                # Return True immediately if any starting cell completes the word;
                # otherwise keep scanning remaining cells
                if dfs(0, r, c):
                    return True

        # Every starting cell failed to form `word`
        return False