class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ni = len(board)
        nj = len(board[0])
        def check(board,i,j,cur,used):
            if cur == len(word):
                return True
            x = word[cur]
            for x,y in [(i,j-1),(i,j+1),(i-1,j),(i+1,j)]:
                if 0<=x<ni and 0<=y<nj and board[x][y] == word[cur] and (x,y) not in used:
                    used.add((x,y))
                    if check(board,x,y,cur+1,used): return True
                    used.discard((x,y))
            else:
                return False
        for x in range(ni):
            for y in range(nj):
                if word[0] == board[x][y] and check(board,x,y,1,set([(x,y)])):
                    return True
        return False

            