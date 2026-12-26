class WordDictionary:
    def __init__(self):
        self.root = {}

    def addWord(self, word: str) -> None:
        node = self.root
        for ch in word:
            node = node.setdefault(ch, {})
        node["#"] = True

    def search(self, word: str) -> bool:
        n = len(word)

        def dfs(node, i):
            while i < n:
                ch = word[i]
                if ch == ".":
                    return any(
                        dfs(child, i + 1)
                        for k, child in node.items()
                        if k != "#"
                    )
                if ch not in node:
                    return False
                node = node[ch]
                i += 1
            return "#" in node

        return dfs(self.root, 0)