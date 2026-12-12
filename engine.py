import csv
from trie import Trie
from max_heap import MaxHeap

class AutocompleteEngine:
    def __init__(self):
        self.trie = Trie()

    def add_word(self, word: str, frequency: int = 1):
        word = word.strip().lower()
        if word:
            self.trie.insert(word, int(frequency))

    def load_words(self, csv_path: str):
        with open(csv_path, newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                self.add_word(row["word"], int(row["frequency"]))

    def suggest(self, prefix: str, limit: int = 5):
        matches = self.trie.words_with_prefix(prefix.lower().strip())
        heap = MaxHeap()
        for word, frequency in matches:
            heap.push(word, frequency)

        results = []
        while heap and len(results) < limit:
            word, frequency = heap.pop()
            results.append({"word": word, "frequency": frequency})
        return results
