class Solution:
    """
    Problem:
        Given an integer array `nums` of unique elements, return all possible
        subsets (the power set). The solution set must not contain duplicate
        subsets, and the subsets can be returned in any order.

    Pattern:
        Backtracking (Implicit Binary Decision Tree DFS with Shared State).

    Intuition:
        - Shared Working Path (`subset`): A single list reused across all
          recursive calls to track the elements chosen along the current branch.
        - Index as Tree Depth (`i`): Represents the current position in `nums`
          being decided. Each recursive call receives its own private `i` and
          branches twice: once including `nums[i]` and once excluding `nums[i]`.
        - Leaf Snapshot (`subset.copy()`): When `i == len(nums)`, every element
          has been decided. Appending `.copy()` allocates a separate list in
          memory so later `.pop()` operations do not erase saved results.
        - Backtrack Step (`subset.pop()`): After the "include" subtree finishes,
          `.pop()` removes `nums[i]` from the end of `subset` so the "exclude"
          subtree runs cleanly without `nums[i]`.

    Complexity:
        - Time Complexity: O(n * 2^n) — there are 2^n total subsets, and
          creating a shallow copy (`subset.copy()`) at each leaf takes up to O(n).
        - Space Complexity: O(n) — auxiliary space for the recursion call stack
          and the shared `subset` list (excluding the O(n * 2^n) output `res`).
    """

    def subsets(self, nums: List[int]) -> List[List[int]]:
        # Stores all completed subset snapshots collected at the leaf nodes
        res = []
        # Single shared list tracking the current branch's active elements
        subset = []

        def dfs(i):
            # Base case: index i has passed the last element, so all choices are made
            if i == len(nums):
                # Save a shallow copy of subset (without .copy(), later pops would empty it)
                res.append(subset.copy())
                # Stop this branch and return control to the previous dfs call
                return

            # Branch 1 (Include): add nums[i] to the shared path and decide on i + 1
            subset.append(nums[i])
            dfs(i + 1)

            # Branch 2 (Exclude): undo the append by popping nums[i], then decide on i + 1
            subset.pop()
            dfs(i + 1)

        # Start exploring the decision tree from index 0 with an empty subset
        dfs(0)
        return res