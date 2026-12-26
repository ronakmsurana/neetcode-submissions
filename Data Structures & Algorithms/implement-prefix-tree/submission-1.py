class TrieNode:
    def __init__(self):
        self.children = [None] * 26
        self.endOfWord = False

class PrefixTree:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        head = self.root
        for i in word:
            p = ord(i)-97
            if not head.children[p]:
                head.children[p] = TrieNode()
            head = head.children[p]
        head.endOfWord = True


    def search(self, word: str) -> bool:
        head = self.root
        for i in word:
            p = ord(i)-97
            if not head.children[p]:
                return False
            head = head.children[p]
        return head.endOfWord
        

    def startsWith(self, prefix: str) -> bool:
        head = self.root
        for i in prefix:
            p = ord(i)-97
            if not head.children[p]:
                return False
            head = head.children[p]
        return True
        