# Smart Autocomplete Engine — Trie + Max Heap

A beginner-friendly Python project that demonstrates:
1. **Trie** for prefix-based word retrieval.
2. **Custom Max Heap** for ranking matches by frequency.
3. **Hash map** (`dict`) for user-specific recent search history.
4. **Streamlit** web interface for live suggestions.

## Requirements
- Python 3.10 or newer (Python 3.12 is suitable)
- Internet connection only for the first-time installation of Streamlit

## Setup on Windows

Open Command Prompt or PowerShell in this project folder.

### 1. Check Python
```bash
py --version
```
If that command does not work, install Python from:
https://www.python.org/downloads/

During installation, tick **Add Python to PATH**.

### 2. Create a virtual environment (recommended)
```bash
py -m venv .venv
```

Activate it in PowerShell:
```powershell
.venv\Scripts\Activate.ps1
```
If PowerShell blocks activation, use Command Prompt instead:
```cmd
.venv\Scripts\activate.bat
```

### 3. Install the requirement
```bash
py -m pip install -r requirements.txt
```

### 4. Run the web app
```bash
py -m streamlit run app.py
```
The app should open in your browser. If it does not, copy the local URL shown in the terminal (usually `http://localhost:8501`).

## How to use
- Enter a user ID, such as `student1`.
- Type a prefix such as `py`, `dat`, or `mach`.
- The app displays up to five matching words, ranked by frequency.
- Select a suggestion and click **Search this word** to save it in that user's recent history.
- Try another user ID to see a separate history.

## Project structure
```text
autocomplete_trie_heap_project/
├── app.py
├── engine.py
├── trie.py
├── max_heap.py
├── history_store.py
├── requirements.txt
├── README.md
├── data/
│   ├── words.csv
│   └── search_history.json
└── tests/
    └── test_engine.py
```

## Data structures and complexity
- Trie insertion: `O(L)` where `L` is the length of the word.
- Trie prefix traversal: `O(P)` to reach the prefix, plus the cost of collecting matching words.
- Heap insertion: `O(log M)` per matching word.
- Extracting top `K`: `O(K log M)` after heap construction.
- User history lookup: average `O(1)` dictionary access; recent-history update is bounded by the configured history size.

The simple educational version places all matching words into the heap. For very large dictionaries, a production implementation can keep a bounded top-K heap while traversing matches.

## Run tests
```bash
py -m unittest discover -s tests -v
```

## Notes
- The sample word list is editable: add rows to `data/words.csv` with `word,frequency`.
- Search history is stored locally in `data/search_history.json`.
- This is a classroom demonstration, not a production search service.
