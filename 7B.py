# 7.B. Planning Program using 8-Queens Problem (with User Input)

BOARD_SIZE = 8
EMPTY = False
QUEEN = True
class EightQueens:
    def __init__(self):
        self.board = [[EMPTY] * BOARD_SIZE for _ in range(BOARD_SIZE)]
        self.queens = 0
        self.horizontal = [-1, 1, -1, 1]
        self.vertical = [1, -1, -1, 1]
    def place_queens(self, column):
        if column >= BOARD_SIZE:
            return True
        if any(self.board[r][column] for r in range(BOARD_SIZE)):
            return self.place_queens(column + 1)
        for row in range(BOARD_SIZE):
            if not self.is_under_attack(row, column):
                self.set_queen(row, column)
                if self.place_queens(column + 1):
                    return True
                self.remove_queen(row, column)
        return False
    def set_queen(self, row, col):
        self.board[row][col] = QUEEN
        self.queens += 1
    def remove_queen(self, row, col):
        self.board[row][col] = EMPTY
        self.queens -= 1
    def is_under_attack(self, row, col):
        for c in range(BOARD_SIZE):
            if self.board[row][c]:
                return True
        for r in range(BOARD_SIZE):
            if self.board[r][col]:
                return True
        for i in range(4):
            r, c = row + self.horizontal[i], col + self.vertical[i]
            while 0 <= r < BOARD_SIZE and 0 <= c < BOARD_SIZE:
                if self.board[r][c]:
                    return True
                r += self.horizontal[i]
                c += self.vertical[i]
        return False
    def display_board(self):
        print("\n    " + "   ".join(str(c + 1) for c in range(BOARD_SIZE)))
        print("  +" + "---+" * BOARD_SIZE)
        for r in range(BOARD_SIZE):
            row_display = f"{r + 1} |"
            for c in range(BOARD_SIZE):
                row_display += " Q |" if self.board[r][c] else " . |"
            print(row_display)
            print("  +" + "---+" * BOARD_SIZE)
        print(f"\n{self.queens} queen(s) on the board.\n")
    def display_positions(self):
        print("Final Queen Positions (row, column):")
        positions = []
        for r in range(BOARD_SIZE):
            for c in range(BOARD_SIZE):
                if self.board[r][c]:
                    positions.append((r + 1, c + 1))
        for pos in positions:
            print(f"Queen at Row {pos[0]}, Column {pos[1]}")
    def get_user_placements(self):
        print("=== 8-Queens Solver ===")
        print("Place your queens manually, then let the system solve the rest.")
        print("Rows and columns are numbered 1 to 8.\n")
        while True:
            try:
                total = int(input("How many queens do you want to place (0-8)? "))
                if 0 <= total <= BOARD_SIZE:
                    break
                print("Enter a number between 0 and 8.")
            except ValueError:
                print("Invalid input. Enter an integer.")
        self.display_board()
        placed = 0
        while placed < total:
            user_input = input(f"Enter position {placed+1}/{total} (row col): ").strip()
            parts = user_input.split()
            if len(parts) != 2:
                print("Enter two numbers like: 2 3")
                continue
            try:
                row, col = int(parts[0]) - 1, int(parts[1]) - 1
            except ValueError:
                print("Enter integers only.")
                continue
            if not (0 <= row < BOARD_SIZE and 0 <= col < BOARD_SIZE):
                print("Values must be between 1 and 8")
                continue
            if self.board[row][col]:
                print("Queen already exists there.")
                continue
            if self.is_under_attack(row, col):
                print("Position under attack! Try again.")
                continue
            self.set_queen(row, col)
            placed += 1
            print(f"Queen placed at [{row + 1}][{col + 1}]")
            self.display_board()
    def solve(self):
        self.get_user_placements()
        user_placed = self.queens
        print(f"You placed {user_placed} queen(s). Solving remaining...\n")
        if self.place_queens(0):
            print("Solution found!\n")
            self.display_board()
            self.display_positions()
        else:
            print("No solution exists with your placement.")
            print("Try different positions.\n")
if __name__ == "__main__":
    game = EightQueens()
    game.solve()