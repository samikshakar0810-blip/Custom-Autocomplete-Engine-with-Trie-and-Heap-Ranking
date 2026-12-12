import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from engine import AutocompleteEngine
from history_store import SearchHistory
from trie import Trie
from max_heap import MaxHeap

class DataStructureTests(unittest.TestCase):
    def test_trie_prefix(self):
        trie = Trie()
        trie.insert("apple", 5)
        trie.insert("app", 10)
        trie.insert("ape", 2)
        self.assertEqual(set(w for w, _ in trie.words_with_prefix("ap")), {"apple", "app", "ape"})

    def test_heap_order(self):
        heap = MaxHeap()
        heap.push("low", 2)
        heap.push("high", 9)
        heap.push("mid", 5)
        self.assertEqual(heap.pop(), ("high", 9))
        self.assertEqual(heap.pop(), ("mid", 5))

    def test_engine_top_five(self):
        engine = AutocompleteEngine()
        for word, freq in [("cat", 2), ("car", 8), ("cart", 5), ("care", 9), ("carry", 3), ("carbon", 7)]:
            engine.add_word(word, freq)
        results = engine.suggest("car", 5)
        self.assertEqual([x["word"] for x in results], ["care", "car", "carbon", "cart", "carry"])

    def test_user_history_separation(self):
        path = os.path.join(os.path.dirname(__file__), "test_history.json")
        try:
            history = SearchHistory(path)
            history.add_search("user_a", "python")
            history.add_search("user_b", "database")
            self.assertEqual(history.get_recent("user_a"), ["python"])
            self.assertEqual(history.get_recent("user_b"), ["database"])
        finally:
            if os.path.exists(path):
                os.remove(path)

if __name__ == "__main__":
    unittest.main()
