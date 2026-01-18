

# Memento (Snapshot of State)
class EditorMemento:
    def __init__(self, content: str):
        self._content = content

    def get_content(self):
        return self._content
        