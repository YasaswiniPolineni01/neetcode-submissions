class TrieNode:
    def __init__(self):
        self.children = {}
        self.isEnd = False


class PrefixTree:

    def __init__(self):
        self.root = TrieNode()

    # Insert a word
    def insert(self, word: str) -> None:

        current = self.root

        for char in word:

            if char not in current.children:
                current.children[char] = TrieNode()

            current = current.children[char]

        current.isEnd = True


    # Search for a complete word
    def search(self, word: str) -> bool:

        current = self.root

        for char in word:

            if char not in current.children:
                return False

            current = current.children[char]

        return current.isEnd


    # Check whether a prefix exists
    def startsWith(self, prefix: str) -> bool:

        current = self.root

        for char in prefix:

            if char not in current.children:
                return False

            current = current.children[char]

        return True
        