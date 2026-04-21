# 7.B. Planning Program using 8-Queens Problem

BOARD_SIZE = 8
EMPTY = 0
QUEEN = 1
class NQueens:
    def __init__(self, size):
        self.size = size
        self.board = [[EMPTY for _ in range(size)] for _ in range(size)]
        self.directions = [(-1, 1), (1, -1), (-1, -1), (1, 1)]
    def solve(self):
        if self._place_queens(0):
            print("\nFinal Queen Positions (row, col):")
            self.display_positions()
            print("\nSolution Found:\n")
            self.display_board()
        else:
            print("No solution exists.")
    def _place_queens(self, col):
        if col >= self.size:
            return True
        for row in range(self.size):
            if not self.is_under_attack(row, col):
                self.board[row][col] = QUEEN
                if self._place_queens(col + 1):
                    return True
                self.board[row][col] = EMPTY
        return False
    def is_under_attack(self, row, col):
        for c in range(self.size):
            if self.board[row][c] == QUEEN:
                return True
        for r in range(self.size):
            if self.board[r][col] == QUEEN:
                return True
        for dr, dc in self.directions:
            r, c = row + dr, col + dc
            while 0 <= r < self.size and 0 <= c < self.size:
                if self.board[r][c] == QUEEN:
                    return True
                r += dr
                c += dc
        return False
    def display_positions(self):
        for col in range(self.size):
            for row in range(self.size):
                if self.board[row][col] == QUEEN:
                    print(f"({row+1}, {col+1})")
    def display_board(self):
        print("   " + " ".join(str(i + 1) for i in range(self.size)))
        for i, row in enumerate(self.board):
            print(f"{i+1:2} " + " ".join("Q" if cell == QUEEN else "." for cell in row))
        print(f"\nTotal Queens Placed: 8")
if __name__ == "__main__":
    solver = NQueens(BOARD_SIZE)
    solver.solve()