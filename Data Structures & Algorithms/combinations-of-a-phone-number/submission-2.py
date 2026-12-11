class Solution:
    """
    Problem:
        Given a string `digits` containing digits from 2-9 inclusive, return all
        possible letter combinations that the number could represent on a phone
        keypad in any order.

    Pattern:
        Fixed-Depth Backtracking (Cartesian Product / Multi-Branch DFS).

    Intuition:
        - Empty Guard: If `digits` is empty, return `[]` immediately rather than
          letting `dfs(0)` hit the base case and append an empty string `""`.
        - Position-by-Position Choices: Parameter `i` tracks which digit in
          `digits` we are currently translating (`0` through `len(digits) - 1`).
        - Keypad Lookup: At level `i`, `keypad[digits[i]]` supplies the 3 or 4
          candidate letters for that digit.
        - Choose -> Explore -> Backtrack: Appends a candidate letter to `subsets`,
          recurses to `i + 1` to pick a letter for the next digit, and pops the
          letter afterward so the loop can test the next candidate cleanly.

    Complexity:
        - Time Complexity: O(n * 4^n) — where n is `len(digits)`. Digits '7' and
          '9' map to 4 letters, producing up to 4^n total combinations, and
          `"".join(subsets)` takes O(n) time to build each combination string.
        - Space Complexity: O(n) — auxiliary space for the recursion call stack
          and the active `subsets` list, both reaching maximum depth n
          (excluding the output list `res`).
    """

    def letterCombinations(self, digits: str) -> List[str]:
        # Edge case: an empty input string should produce an empty list, not [""]
        if digits == "":
            return []

        # Map each digit character ('2'-'9') to its list of keypad letters
        keypad = {
            "2": ["a", "b", "c"],
            "3": ["d", "e", "f"],
            "4": ["g", "h", "i"],
            "5": ["j", "k", "l"],
            "6": ["m", "n", "o"],
            "7": ["p", "q", "r", "s"],
            "8": ["t", "u", "v"],
            "9": ["w", "x", "y", "z"],
        }

        subsets = []  # Tracks the characters chosen along the current path
        res = []      # Collects all completed letter combination strings

        # i: index of the current digit in `digits` we are choosing a letter for
        def dfs(i):
            # Base case: every digit has contributed one letter; join them into
            # a single string and record the completed combination
            if i == len(digits):
                res.append("".join(subsets))
                return

            # Fetch the candidate letters mapped to the current digit
            letters = keypad[digits[i]]

            # Try each mapped letter for `digits[i]`
            for x in letters:
                # 1. Choose: add letter `x` to the current combination
                subsets.append(x)

                # 2. Explore: advance to the next digit position `i + 1`
                dfs(i + 1)

                # 3. Backtrack: remove `x` so the next iteration starts fresh
                subsets.pop()

        # Start building combinations from the first digit (index 0)
        dfs(0)
        return res