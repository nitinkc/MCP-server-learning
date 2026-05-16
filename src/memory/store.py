
class MemoryStore:
    def __init__(self):
        self.data = []

    def save(self, prompt, response):
        self.data.append({'prompt': prompt, 'response': response})

    def all(self):
        return self.data
