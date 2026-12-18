class Solution:
    def solve(self, board: List[List[str]]) -> None:
        """
        Pattern: Reverse Boundary DFS (In-Place Temporary Marker)

        Core Idea:
        - Do NOT run DFS from the middle to test if an "O" is trapped.
        - Instead, run DFS ONLY from the 4 outer borders. It only ever visits
          "O" cells connected (up/down/left/right) to an edge and stamps them "T".
        - Any middle "O" disconnected from the border is never even visited by
          DFS—so after the border loops finish, any "O" still left MUST be
          surrounded.
        """

        # DFS helper: stamps border-connected "O" cells as "T" (temporary safe).
        # No `visit` set is needed because changing "O" -> "T" marks cells
        # in-place and prevents infinite loops automatically.
        def dfs(row, col):
            # Stop if out of bounds, or if the cell is not "O"
            # (handles both "X" walls and "T" cells already stamped safe).
            # Bounds checks run first so `board[row][col]` is always safe to read.
            if (row < 0 or col < 0 or row == len(board) or col == len(board[0]) or board[row][col] != "O"):
                return

            # Mark this cell safe (also marks it visited for this pass)
            board[row][col] = "T"

            # Spread to all 4 orthogonal neighbors (up, down, right, left).
            # Diagonals do not count as connected.
            dfs(row - 1, col)
            dfs(row + 1, col)
            dfs(row, col + 1)
            dfs(row, col - 1)

        # --- Border Launch 1: Top Row & Bottom Row ---
        # `row_item` walks across column indices: 0 .. len(board[0]) - 1.
        # Non-"O" border cells return immediately on the first line of `dfs`.
        for row_item in range(len(board[0])):
            dfs(0, row_item)
            dfs(len(board) - 1, row_item)

        # --- Border Launch 2: Left Column & Right Column ---
        # `col_item` walks down row indices: 0 .. len(board) - 1.
        for col_item in range(len(board)):
            dfs(col_item, 0)
            dfs(col_item, len(board[0]) - 1)

        # --- Final Single-Pass Cleanup (No DFS needed here) ---
        # Every cell's fate is already decided:
        # - "T": reached from a border -> restore back to "O"
        # - "O": never reached by any border DFS -> capture to "X"
        # - "X": wall all along -> leave untouched
        # `elif` is required so a restored "O" doesn't immediately get flipped to "X".
        for row in range(len(board)):
            for col in range(len(board[0])):
                if board[row][col] == "T":
                    board[row][col] = "O"
                elif board[row][col] == "O":
                    board[row][col] = "X"