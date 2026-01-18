from editor_memento import EditorMemento

# Caretaker (Undo History)
class History:
    def __init__(self):
        self._history = []

    def push(self, memento: EditorMemento):
        self._history.append(memento)

    def pop(self):
        if not self._history:
            return None
        return self._history.pop()