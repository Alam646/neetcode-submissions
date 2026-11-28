class TrieNode:
    def __init__(self):
        # Maps each character (str) to its next child TrieNode
        self.letters = {}
        # Marks whether a complete inserted word ends at this exact node
        self.endofWord = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()
        
    def addWord(self, word: str) -> None:
        temp = self.root

        for x in word:
            if x not in temp.letters:
                temp.letters[x] = TrieNode()
            temp = temp.letters[x]
        
        temp.endofWord = True

    def search(self, word: str) -> bool:

        def mod_dfs(index, curr):
            if index == len(word):
                return curr.endofWord
            
            if word[index] != ".":
                if word[index] not in curr.letters:
                    return False
                else:
                    return mod_dfs(index+1, curr.letters[word[index]])


            if word[index] == ".":
                for x in curr.letters.values():
                    if mod_dfs(index + 1, x):
                        return True

            return False
        
        return mod_dfs(0,self.root)


