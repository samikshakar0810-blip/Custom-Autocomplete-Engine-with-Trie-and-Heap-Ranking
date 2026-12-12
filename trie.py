class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False
        self.frequency = 0

class Trie:
    """Trie supporting insertion and retrieval of all words for a prefix."""
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str, frequency: int = 1):
        node = self.root
        for char in word:
            node = node.children.setdefault(char, TrieNode())
        node.is_end_of_word = True
        # If a word is inserted more than once, accumulate its frequency.
        node.frequency += frequency

    def words_with_prefix(self, prefix: str):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return []
            node = node.children[char]

        results = []
        self._collect(node, prefix, results)
        return results

    def _collect(self, node, current_word, results):
        if node.is_end_of_word:
            results.append((current_word, node.frequency))
        for char, child in node.children.items():
            self._collect(child, current_word + char, results)
