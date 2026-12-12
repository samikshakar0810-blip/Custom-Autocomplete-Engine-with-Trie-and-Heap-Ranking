import json
import os
from collections import deque

class SearchHistory:
    """
    Hash-map based personalization.
    Python dictionaries use hashing to map each user ID to that user's recent searches.
    """
    def __init__(self, file_path="data/search_history.json", max_items=10):
        self.file_path = file_path
        self.max_items = max_items
        self.user_history = {}
        self._load()

    def _load(self):
        if os.path.exists(self.file_path):
            try:
                with open(self.file_path, "r", encoding="utf-8") as file:
                    raw = json.load(file)
                self.user_history = {
                    user_id: deque(words, maxlen=self.max_items)
                    for user_id, words in raw.items()
                }
            except (json.JSONDecodeError, OSError):
                self.user_history = {}

    def _save(self):
        os.makedirs(os.path.dirname(self.file_path) or ".", exist_ok=True)
        serializable = {user: list(words) for user, words in self.user_history.items()}
        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(serializable, file, indent=2, ensure_ascii=False)

    def add_search(self, user_id: str, word: str):
        user_id = user_id.strip() or "guest"
        word = word.strip().lower()
        if not word:
            return
        # Dict key lookup is hash-based; each user has an independent deque.
        history = self.user_history.setdefault(user_id, deque(maxlen=self.max_items))
        if word in history:
            history.remove(word)
        history.appendleft(word)
        self._save()

    def get_recent(self, user_id: str, limit=5):
        user_id = user_id.strip() or "guest"
        return list(self.user_history.get(user_id, []))[:limit]
