class ChatMemory:
    def __init__(self, max_turns=5):
        self.history = []
        self.max_turns = max_turns

    def add(self, user, bot):
        self.history.append((user, bot))
        if len(self.history) > self.max_turns:
            self.history.pop(0)

    def get(self):
        return self.history