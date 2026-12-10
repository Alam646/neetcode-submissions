class Solution:
    """
    Problem:
        Given a string `s`, partition `s` such that every substring of the
        partition is a palindrome. Return all possible palindrome partitionings
        of `s`.

    Pattern:
        Backtracking with Substring Slicing & Two-Pointer Pruning.

    Intuition:
        - Start Index Tracking (`i`): `dfs(i)` represents partitioning the
          remaining untouched suffix of `s` starting at index `i`.
        - Cut Sweep (`j`): A single `for` loop sweeps ending index `j` from `i`
          to `len(s) - 1`, testing every candidate prefix `s[i : j + 1]`.
        - Early Pruning: A two-pointer check (`left` and `right` moving inward)
          verifies whether `s[i : j + 1]` is a palindrome *before* branching.
          Non-palindromic slices are skipped immediately.
        - Jump Past the Cut (`dfs(j + 1)`): Because `s[i : j + 1]` consumes all
          characters through `j`, the next recursive call begins at `j + 1`.
        - Base Case (`i == len(s)`): Since only valid palindromes are ever
          appended, reaching the end of `s` guarantees `subsets` holds a
          complete, valid partitioning.

    Complexity:
        - Time Complexity: O(n * 2^n) — where n is `len(s)`. A string of length
          n has n - 1 gaps between characters, giving up to 2^(n - 1) possible
          partitionings; each branch takes O(n) time to slice, validate, and
          copy into `res`.
        - Space Complexity: O(n) — auxiliary space for the recursion stack and
          the active `subsets` path, both reaching at most depth n (excluding
          the output list `res`).
    """

    def partition(self, s: str) -> List[List[str]]:
        subsets = []  # Tracks the current list of palindrome substrings along this path
        res = []      # Collects all completed valid partitionings

        # i: starting index of the remaining unpartitioned portion of `s`
        def dfs(i):
            # Base case: `i` passed the last index, meaning the entire string
            # has been split into valid palindromes
            if i == len(s):
                res.append(subsets.copy())
                return

            # Try every possible ending index `j` for the next slice starting at `i`
            for j in range(i, len(s)):
                # Extract the candidate substring from `i` through `j` inclusive
                slice_sub = s[i : j + 1]

                # Two-pointer check to verify whether `slice_sub` is a palindrome
                # without mutating `i` or `j`
                left = i
                right = j
                is_pal = True
                while left < right:
                    if s[left] != s[right]:
                        is_pal = False
                    left += 1
                    right -= 1

                # Only branch deeper if the current slice is a valid palindrome
                if is_pal == True:
                    # 1. Choose: add the valid palindrome slice to the current path
                    subsets.append(slice_sub)

                    # 2. Explore: partition the remaining string starting right
                    #    after the cut at `j + 1`
                    dfs(j + 1)

                    # 3. Backtrack: remove the slice so the loop can test the
                    #    next ending index `j` cleanly
                    subsets.pop()

        # Begin partitioning from the start of the string (index 0)
        dfs(0)
        return res