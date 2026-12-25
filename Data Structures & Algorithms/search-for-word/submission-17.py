class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ni, nj, nw = len(board), len(board[0]), len(word)

        def check(i, j, cur):
            if board[i][j] != word[cur]:
                return False
            if cur == nw - 1:
                return True
            ch = board[i][j]
            board[i][j] = '#'
            nxt = cur + 1
            if ((i > 0 and check(i - 1, j, nxt)) or
                (i + 1 < ni and check(i + 1, j, nxt)) or
                (j > 0 and check(i, j - 1, nxt)) or
                (j + 1 < nj and check(i, j + 1, nxt))):
                return True
            board[i][j] = ch
            return False

        for i in range(ni):
            for j in range(nj):
                if check(i, j, 0):
                    return True
        return False