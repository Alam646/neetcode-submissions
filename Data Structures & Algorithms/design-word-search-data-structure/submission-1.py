class TrieNode:
    def __init__(self):
        # Maps each character (str) to its next child TrieNode
        self.letters = {}
        # Marks whether a complete inserted word ends at this exact node
        self.endofWord = False


class WordDictionary:
    def __init__(self):
        # Anchor node at the top of the tree; never moves
        self.root = TrieNode()

    # Time: O(n) | Space: O(n) in the worst case (all new nodes), where n = len(word)
    def addWord(self, word: str) -> None:
        # Temporary pointer that walks down the tree without moving self.root
        temp = self.root

        for x in word:
            # Create a new node only if this character path doesn't exist yet
            if x not in temp.letters:
                temp.letters[x] = TrieNode()

            # Step the pointer forward into the child node for character x
            temp = temp.letters[x]

        # Mark the final node's switch so full-word searches know a word ends here
        temp.endofWord = True

    # Time: O(n) without wildcards, O(26^n) worst-case with wildcards | Space: O(n) recursion stack
    def search(self, word: str) -> bool:
        # Recursive DFS helper needed to explore and backtrack across multiple branches on '.'
        def mod_dfs(index, curr):
            # Base case: matched all characters in word, verify a complete word ends here
            if index == len(word):
                return curr.endofWord

            # Case 1: Normal letter—only one possible path to follow
            if word[index] != ".":
                if word[index] not in curr.letters:
                    return False
                else:
                    return mod_dfs(index + 1, curr.letters[word[index]])

            # Case 2: Wildcard '.'—try every outgoing child TrieNode at this level
            if word[index] == ".":
                for x in curr.letters.values():
                    # Short-circuit and return True as soon as any single branch succeeds
                    if mod_dfs(index + 1, x):
                        return True

            # None of the branches matched the rest of the word
            return False

        # Start the recursive search at index 0 from the root node
        return mod_dfs(0, self.root)