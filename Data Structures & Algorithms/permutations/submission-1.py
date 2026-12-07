class Solution:
    """
    Problem:
        Given an array `nums` of distinct integers, return all possible
        permutations in any order.

    Pattern:
        Backtracking (Full-Pool Permutation Tree with Shared Working Path).

    Intuition:
        - Shared Working Path (`subset`): A single list reused across recursive
          calls to build one permutation slot by slot.
        - Full-Pool Branching (`for x in nums`): Because element order matters
          (e.g., `[1, 2, 3]` and `[2, 1, 3]` are distinct), every recursive call
          scans all of `nums` rather than restricting choices to a forward index.
        - Duplicate-Element Guard (`if x not in subset`): Since all numbers in
          `nums` are unique, checking membership in `subset` ensures each value
          is used at most once in the current permutation.
        - Leaf Snapshot (`len(subset) == len(nums)`): Once all slots are filled,
          `subset.copy()` saves a shallow snapshot before `.pop()` unwinds the
          current branch for the next candidate.

    Complexity:
        - Time Complexity: O(n * n!) — there are n! valid permutations, and
          copying each finished permutation of length n into `res` takes O(n).
        - Space Complexity: O(n) — auxiliary space for the recursion call stack
          and the shared `subset` list (excluding the O(n * n!) output `res`).
    """

    def permute(self, nums: List[int]) -> List[List[int]]:
        # Single shared list tracking the active permutation being built
        subset = []
        # Stores all completed permutation snapshots
        res = []

        def mod_dfs():
            # Base case: all positions are filled, so save a copy and backtrack
            if len(subset) == len(nums):
                res.append(subset.copy())
                return

            # Try every number in nums for the next open slot in subset
            for x in nums:
                # Only pick numbers not already used in the current branch
                if x not in subset:
                    # Choose x, recurse to fill remaining slots, then undo the choice
                    subset.append(x)
                    mod_dfs()
                    subset.pop()

        # Start building permutations from an empty list
        mod_dfs()
        return res