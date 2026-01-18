from editor_memento import EditorMemento

# Originator
class TextEditor:
    
    def __init__(self):
        self._content = ""      #_content is intentionally private → internal state is hidden
        
    def write(self, content: str):
        self._content += content
        
    def get_content(self):
        return self._content
        
    def save(self):
        # Create a snapshot of current state
        return EditorMemento(self._content)
        
    def restore(self, memento: EditorMemento):
        # Restore previous state
        self._content = memento.get_content()