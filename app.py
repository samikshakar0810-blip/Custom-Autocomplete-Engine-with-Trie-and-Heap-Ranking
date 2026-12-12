import streamlit as st
from engine import AutocompleteEngine
from history_store import SearchHistory

st.set_page_config(page_title="Smart Autocomplete", page_icon="🔎", layout="centered")

@st.cache_resource
def load_engine():
    engine = AutocompleteEngine()
    engine.load_words("data/words.csv")
    return engine

@st.cache_resource
def load_history():
    return SearchHistory("data/search_history.json")

engine = load_engine()
history = load_history()

st.title("🔎 Smart Autocomplete Engine")
st.caption("Trie + Max Heap + User Search History")
st.write("Start typing a word. Suggestions update as you type.")

user_id = st.text_input("User ID", value="guest_01", help="Use any simple ID to keep a separate recent-search history.")
query = st.text_input("Search", placeholder="Try: py, dat, mach...")
prefix = query.strip().lower()

if prefix:
    suggestions = engine.suggest(prefix, limit=5)
    recent = history.get_recent(user_id, limit=5)

    st.subheader("Top 5 suggestions")
    if suggestions:
        for item in suggestions:
            st.write(f"**{item['word']}**  —  frequency: {item['frequency']}")
        chosen = st.selectbox("Choose a suggestion to search", [""] + [x["word"] for x in suggestions])
        if chosen and st.button("Search this word"):
            history.add_search(user_id, chosen)
            st.success(f"Added **{chosen}** to your recent searches.")
            st.rerun()
    else:
        st.info("No matching words found. Try another prefix.")

    st.subheader("Your recent searches")
    if recent:
        for word in recent:
            st.write(f"• {word}")
    else:
        st.caption("No search history for this user yet.")

with st.expander("How this demo works"):
    st.markdown("""
    - **Trie:** finds words that begin with the entered prefix.
    - **Max heap:** ranks matching words by frequency and returns the top five.
    - **Hash map:** stores recent searches separately for each user ID.
    - **JSON file:** keeps search history between app restarts.
    """)
