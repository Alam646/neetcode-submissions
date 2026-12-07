class Solution:
    """
    Problem:
        Given an integer array `nums` that may contain duplicates, return all
        possible subsets (the power set) without duplicate subsets, in any order.

    Pattern:
        Backtracking (Sorted Include/Skip Decision Tree with Duplicate-Sibling Pruning).

    Intuition:
        - Pre-Sorting (`nums.sort()`): Groups identical numbers together so all
          duplicate values sit at adjacent indices.
        - Shared Working Path (`subset`): A single list reused across recursive
          calls to track the elements included in the current subset.
        - Include Branch (`dfs(i + 1)`): Appends `nums[i]` and moves to `i + 1`,
          allowing subsequent copies of the same value to be chosen at deeper
          levels (e.g., forming `[1, 1]` from `[1, 1, 2]`).
        - Duplicate-Skipping Loop: After `subset.pop()` undoes the include choice,
          advances `i` past all adjacent duplicates so the skip branch (`dfs(i + 1)`)
          jumps directly to the next distinct number and never regenerates an
          identical subset.
        - Leaf Snapshot (`i == len(nums)`): Saves `subset.copy()` once every
          index has been decided, capturing valid subsets of all lengths.

    Complexity:
        - Time Complexity: O(n * 2^n) — sorting takes O(n log n), and in the worst
          case (all elements distinct) there are 2^n subsets, each taking up to
          O(n) time to copy into `res`.
        - Space Complexity: O(n) — auxiliary space for the recursion call stack
          and the shared `subset` path (excluding the O(n * 2^n) output `res`).
    """

    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        # Single shared list tracking the active subset along the current branch
        subset = []
        # Stores all unique subset snapshots
        res = []

        # Sort in-place so duplicate values sit side by side
        nums.sort()

        def dfs(i):
            # Base case: all elements have been decided, so save a snapshot and return
            if i == len(nums):
                res.append(subset.copy())
                return

            # Branch 1 (Include): pick nums[i] and advance to i + 1
            subset.append(nums[i])
            dfs(i + 1)

            # Backtrack: remove nums[i] before exploring the skip branch
            subset.pop()

            # Skip past all adjacent duplicates so the skip branch never repeats a subset
            while i + 1 < len(nums) and nums[i] == nums[i + 1]:
                i += 1

            # Branch 2 (Skip): jump to the first index holding a different value
            dfs(i + 1)

        # Start exploring the decision tree from index 0
        dfs(0)
        return res