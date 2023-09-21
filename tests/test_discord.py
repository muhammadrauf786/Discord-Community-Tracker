import pytest
from src.data_store import DataStore

def test_data_store():
    store = DataStore()
    store.add_message(123, "Alice", "Hello")
    messages = store.get_messages(123)
    assert len(messages) == 1
    assert messages[0]['author'] == "Alice"
    
    store.clear(123)
    assert len(store.get_messages(123)) == 0
