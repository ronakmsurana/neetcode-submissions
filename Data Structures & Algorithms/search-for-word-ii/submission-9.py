class Trie:
    def __init__(self, words=None):
        self.children = {}
        self.is_end = False
        self.used = False
        if words is not None:
            self.__build(words)
    
    def __build(self, words):
        for word in words:
            self.insert(word)
    
    def insert(self, word, inx = 0):
        if inx >= len(word):
            self.is_end = True
            return
        
        if word[inx] in self.children:
            child = self.children[word[inx]]
        else:
            child = Trie()
            self.children[word[inx]] = child
        
        child.insert(word, inx + 1)



class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        rows, cols = len(board), len(board[0])
        trie = Trie(words)

        seen = set()
        res = []
        path = []
        runs = 0
        def dfs(row, col, trie_node):
            # print(row, col, seen, path)
            nonlocal runs
            runs += 1
            if runs > 200:
                # print("run")
                return
            if row < 0 or col < 0 or row >= rows or col >= cols:
                return False
            if (row, col) in seen:
                return False
            
            cur_char = board[row][col]
            if cur_char not in trie_node.children:
                return False
            
            path.append(cur_char)
            child = trie_node.children[cur_char]    
            if child.is_end and not child.used:
                res.append("".join(path)) 
                child.used = True

            seen.add((row, col))
            directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
            for x, y in directions:
                dfs(row + x, col + y, child)
            
            seen.remove((row, col))
            path.pop()



        for r in range(rows):
            for c in range(cols):
                dfs(r, c, trie)

        return res
            