import json
from pathlib import Path

class JarvisMemory:

    def __init__(self):
        self.file = Path("jarvis_memory.json")
        self.data = self.load()

    def load(self):
        if self.file.exists():
            try:
                return json.loads(
                    self.file.read_text(encoding="utf-8")
                )
            except (json.JSONDecodeError, OSError):
                return {}

        return {}

    def remember(self, key, value):
        self.data[key] = value
        self.save()
        return "I will remember that, sir."

    def recall(self, key):
        return self.data.get(key, "I don't remember that, sir.")

    def save(self):
        self.file.write_text(
            json.dumps(self.data, indent=4),
            encoding="utf-8"
        )

    def forget(self, key):
        self.data.pop(key, None)
        self.save()
        return "Memory updated, sir."
