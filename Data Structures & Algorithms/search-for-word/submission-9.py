class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ni = len(board)
        nj = len(board[0])
        def check(board,i,j,cur):
            if cur == len(word):
                return True
            c = word[cur]
            for x,y in [(i,j-1),(i,j+1),(i-1,j),(i+1,j)]:
                if 0<=x<ni and 0<=y<nj and board[x][y] == word[cur] and board[x][y] != 1:
                    board[x][y] = 1
                    if check(board,x,y,cur+1): return True
                    board[x][y] = c
            else:
                return False
        for x in range(ni):
            for y in range(nj):
                if word[0] == board[x][y]: 
                    board[x][y] = 1
                    if check(board,x,y,1):
                        return True
                    board[x][y] = word[0]
        return False

            