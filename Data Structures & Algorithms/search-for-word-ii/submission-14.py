class Solution:
    def __init__(self):
        self.children = {}
    def addWord(self, word: str,index) -> None:
        curr_node_level = self.children
        for char in word:
            if char in curr_node_level:
                curr_node_level = curr_node_level[char]
            else:
                curr_node_level[char] = {}
                curr_node_level = curr_node_level[char]
        curr_node_level["#"] = index
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        ni = len(board)
        nj = len(board[0])
        for i,word in enumerate(words):
            self.addWord(word,i)
        res = []
        runs = 0
        def dfs(x,y,cur):
            nonlocal runs
            runs += 1
            if runs > 150:
                # print("run")
                return
            if x<0 or x>=ni or y<0 or y>=nj : return
            if board[x][y] == -1  or board[x][y] not in cur: return
            c = board[x][y]
            board[x][y] = -1
            cur = cur[c]
            if '#' in cur:
                res.append(words[cur['#']])
                del cur['#']
            dfs(x + 1, y, cur)
            dfs(x - 1, y, cur)
            dfs(x, y + 1, cur)
            dfs(x, y - 1, cur)
            board[x][y] = c
        cur = self.children
        for i in range(ni):
            for j in range(nj):
                dfs(i,j,cur)
        return res
