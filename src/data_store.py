from collections import defaultdict
import datetime

class DataStore:
    def __init__(self):
        # Store messages by channel_id, reset daily
        self.messages = defaultdict(list)
        self.last_reset = datetime.datetime.now().date()

    def add_message(self, channel_id, author, content):
        self._check_reset()
        self.messages[channel_id].append({
            "author": author,
            "content": content,
            "time": datetime.datetime.now().isoformat()
        })

    def get_messages(self, channel_id):
        self._check_reset()
        return self.messages[channel_id]

    def clear(self, channel_id):
        self.messages[channel_id] = []

    def _check_reset(self):
        # To comply with privacy constraints (24-hour cycle)
        now = datetime.datetime.now().date()
        if now > self.last_reset:
            self.messages.clear()
            self.last_reset = now
