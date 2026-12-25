class Letter:
    def __init__(self, letter: str = ""):
        self.letter = letter
        self.neighbours = []
        self.visited = False

class Board:
    def __init__(self, board: List[List[str]]):
        # storage
        self.board = []

        # build the letters
        for line in board:
            row = []
            for letter in line:
                row.append(Letter(letter))
            self.board.append(row)

        # join neighbours
        for y, line in enumerate(self.board):
            for x, letter in enumerate(line):
                for ny, nx in [(y,x+1), (y,x-1), (y-1,x), (y+1,x)]:
                    if ny >= 0 and ny < len(self.board) and nx >= 0 and nx < len(line):
                        letter.neighbours.append(self.board[ny][nx])


class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        b = Board(board)

        def walk(letter, i=0):
            if word[i] != letter.letter:
                return False
            
            if i == len(word) - 1:
                return True
            
            letter.visited = True
            for n in letter.neighbours:
                if n.visited:
                    continue
                if walk(n, i+1):
                    return True
            letter.visited = False
            return False

        for line in b.board:
            for letter in line:
                if walk(letter):
                    return True
        return False
        

        

        