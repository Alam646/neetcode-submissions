class Solution:
    """
    Problem:
        Given an array of distinct integers `nums` and an integer `target`,
        return all unique combinations of `nums` where the chosen numbers sum
        to `target`. The same number may be chosen an unlimited number of times,
        and combinations can be returned in any order.

    Pattern:
        Backtracking (Include-and-Stay vs. Skip-and-Advance Decision Tree with Pruning).

    Intuition:
        - Shared Working Path (`subset`): A single list reused across recursive
          calls to track the numbers chosen along the current branch.
        - Include-and-Stay Branch (`mod_dfs(i, nums[i] + total)`): Appends
          `nums[i]` to `subset` and keeps the index at `i` so the same element
          can be selected repeatedly.
        - Skip-and-Advance Branch (`subset.pop()`, `mod_dfs(i + 1, total)`):
          Backtracks by removing `nums[i]` and advances to `i + 1`, permanently
          ruling out `nums[i]` so duplicate combinations in different orders
          (such as `[2, 5]` and `[5, 2]`) are never generated.
        - Target Hit & Pruning: Saves `subset.copy()` the moment `total == target`,
          and immediately returns when `total > target` (valid because all
          elements in `nums` are positive) or `i == len(nums)`.

    Complexity:
        - Time Complexity: O(2^(t/m)) — where `t` is `target` and `m` is the
          minimum value in `nums`. The maximum depth of the decision tree is
          `t/m` (picking the smallest number repeatedly), yielding at most
          2^(t/m) nodes in the binary recursion tree.
        - Space Complexity: O(t/m) — auxiliary space for the recursion call
          stack and the shared `subset` path, which holds at most `t/m`
          elements at once (excluding the output list `res`).
    """

    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        # Stores all valid combination snapshots whose elements sum to target
        res = []
        # Single shared list tracking the active numbers in the current branch
        subset = []

        def mod_dfs(i, total):
            # Base case 1 (Hit): running sum matches target, so save a snapshot and return
            if total == target:
                res.append(subset.copy())
                return
            # Base case 2 (Prune): no elements left to check, or sum already overshot target
            elif i == len(nums) or total > target:
                return

            # Branch 1 (Include & stay): add nums[i] and stay at index i to allow unlimited reuse
            subset.append(nums[i])
            mod_dfs(i, nums[i] + total)

            # Branch 2 (Skip & advance): pop nums[i] to undo the choice, then move forward to i + 1
            subset.pop()
            mod_dfs(i + 1, total)

        # Start exploring the decision tree from index 0 with an initial sum of 0
        mod_dfs(0, 0)
        return res