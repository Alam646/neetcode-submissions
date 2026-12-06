class Solution:
    """
    Problem:
        Given a collection of candidate numbers (`candidates`) that may contain
        duplicates and a target number (`target`), return all unique combinations
        where the candidate numbers sum to `target`. Each index in `candidates`
        may be used at most once.

    Pattern:
        Backtracking (Sorted Include/Skip Decision Tree with Duplicate-Sibling Pruning).

    Intuition:
        - Pre-Sorting (`candidates.sort()`): Groups identical numbers together so
          all duplicate values sit at adjacent indices.
        - Include Branch (`mod_dfs(i + 1, candidates[i] + total)`): Uses the element
          at index `i` once and moves to `i + 1` (allowing a second copy of the
          same number to be picked deeper in the same combination, e.g., `[2, 2, 4]`).
        - Duplicate-Skipping Loop: Before taking the "skip" branch for `candidates[i]`,
          advances `i` past every adjacent copy of the same value so the skip branch
          never starts an identical subtree with the same number.
        - Target Hit & Pruning: Saves `subset.copy()` when `total == target`, and
          stops early when `total > target` or `i == len(candidates)`.

    Complexity:
        - Time Complexity: O(n * 2^n) — sorting takes O(n log n), and in the worst
          case (all unique elements) there are 2^n subsets, each taking up to O(n)
          to copy into `res`.
        - Space Complexity: O(n) — auxiliary space for the recursion stack and the
          shared `subset` path (excluding the output list `res`).
    """

    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        # Stores all unique combination snapshots summing to target
        res = []
        # Single shared list tracking the active numbers along the current branch
        subset = []

        # Sort in-place so identical numbers are adjacent and easy to skip over
        candidates.sort()

        def mod_dfs(i, total):
            # Base case 1 (Hit): running sum equals target, save a shallow copy
            if total == target:
                res.append(subset.copy())
                return
            # Base case 2 (Prune): ran out of elements or running sum overshot target
            elif i == len(candidates) or total > target:
                return

            # Branch 1 (Include): take candidates[i] and advance to i + 1 (at most once per index)
            subset.append(candidates[i])
            mod_dfs(i + 1, candidates[i] + total)

            # Backtrack: undo the include choice before exploring the skip branch
            subset.pop()

            # Skip past all adjacent duplicates so we don't generate duplicate combinations
            while i + 1 < len(candidates) and candidates[i] == candidates[i + 1]:
                i += 1

            # Branch 2 (Skip): jump to the first index with a different value
            mod_dfs(i + 1, total)

        # Start exploring from index 0 with a running sum of 0
        mod_dfs(0, 0)
        return res