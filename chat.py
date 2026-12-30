class ChatHistory:
    def __init__(self):
        self.messages = []

    def add(self, text):
        self.messages.append(text)

    def show(self):
        print("灵枢：当前聊天记录：")
        for i, msg in enumerate(self.messages):
            print(f"{i + 1}. {msg}")

    def clear(self):
        self.messages = []