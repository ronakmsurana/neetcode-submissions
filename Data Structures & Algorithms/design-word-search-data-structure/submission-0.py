class TrieNode:
    def __init__(self):
        self.children = [None] * 26
        self.endOfWord = False
class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        head = self.root
        for i in word:
            p = ord(i)-97
            if not head.children[p]:
                head.children[p] = TrieNode()
            head = head.children[p]
        head.endOfWord = True

    def search(self, word: str) -> bool:
        head = self.root
        n = len(word)
        def find(head,x):
            if not head: return False
            if x == n:
                return head.endOfWord
            i = word[x]
            if i=='.': 
                for j in range(26):
                    if find(head.children[j],x+1):
                        return True
                return False
            p = ord(i)-97
            if not head.children[p]:
                return False
            return find(head.children[p],x+1)
        return find(head,0)
