from text_editor import TextEditor
from history import History


def main():
    editor = TextEditor()
    history = History()

    editor.write("Hello")
    history.push(editor.save())

    editor.write(" World")
    history.push(editor.save())

    editor.write("!!!")

    print("Current:", editor.get_content())

    editor.restore(history.pop())
    print("After undo:", editor.get_content())

    editor.restore(history.pop())
    print("After second undo:", editor.get_content())


if __name__ == "__main__":
    main()
