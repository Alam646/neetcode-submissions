class Solution:
    """
    Problem:
        Given `n` pairs of parentheses, generate all combinations of well-formed
        parentheses strings.

    Pattern:
        Backtracking (Constrained Binary Decision Tree with Shared Working List).

    Intuition:
        - Shared Working Path (`subset`): A single list of characters mutated
          in-place to build one candidate string of length `2 * n`.
        - Open-Parenthesis Guard (`open < n`): Allows adding `(` only while
          fewer than `n` opening parentheses have been placed.
        - Close-Parenthesis Guard (`closed < open`): Allows adding `)` only when
          there is at least one unmatched `(` currently open, pruning invalid
          prefixes (like `())`) before they ever form.
        - Independent Branches: Using two separate `if` blocks lets the recursion
          explore both adding `(` and adding `)` whenever both rules hold.
        - Leaf Snapshot (`len(subset) == n * 2`): Joins the shared character list
          into a new string once all `n` pairs are placed.

    Complexity:
        - Time Complexity: O(4^n / sqrt(n)) — governed by the n-th Catalan number
          C_n ~ 4^n / (n^(3/2) * sqrt(pi)), multiplied by O(n) at each valid leaf
          to join `subset` into a string.
        - Space Complexity: O(n) — auxiliary space for the recursion stack (max
          depth 2n) and the shared `subset` list (excluding the output `res`).
    """

    def generateParenthesis(self, n: int) -> List[str]:
        # Stores all valid well-formed parentheses strings
        res = []
        # Single shared list tracking characters along the active branch
        subset = []

        def dfs(open, closed):
            # Base case: all n pairs (2 * n characters) are placed; save string snapshot
            if len(subset) == n * 2:
                res.append("".join(subset))
                return

            # Branch 1: add '(' if we haven't used all n opening parentheses yet
            if open < n:
                subset.append("(")
                dfs(open + 1, closed)
                subset.pop()

            # Branch 2: add ')' only if there is an unmatched '(' waiting to close
            if closed < open:
                subset.append(")")
                dfs(open, closed + 1)
                subset.pop()

        # Start with 0 open and 0 closed parentheses
        dfs(0, 0)
        return res