class PrefixTree:

    def __init__(self):
        self.words,self.pres = set(),set()

    def insert(self, word: str) -> None:
        self.words.add(word)
        for i in range(len(word), 0, -1):
            t = word[:i]
            if t in self.pres:
                break
            self.pres.add(t)
    def search(self, word: str) -> bool:
        return word in self.words

    def startsWith(self, prefix: str) -> bool:
        return prefix in self.pres
        