class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ni = len(board)
        nj = len(board[0])
        v = [[0] * nj for _ in range(ni)]
        def check(board,i,j,cur):
            if cur == len(word):
                return True
            x = word[cur]
            for x,y in [(i,j-1),(i,j+1),(i-1,j),(i+1,j)]:
                if 0<=x<ni and 0<=y<nj and board[x][y] == word[cur] and v[x][y] != 1:
                    v[x][y] = 1
                    if check(board,x,y,cur+1): return True
                    v[x][y] = 0
            else:
                return False
        for x in range(ni):
            for y in range(nj):
                if word[0] == board[x][y]: 
                    v[x][y] = 1
                    if check(board,x,y,1):
                        return True
                    v[x][y] = 0
        return False

            