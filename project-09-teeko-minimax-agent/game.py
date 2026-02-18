import random

class TeekoPlayer:
 """ An object representation for an AI game player for the game Teeko. """
 def __init__(self):
 """ Initializes a TeekoPlayer object by randomly selecting red or black as its piece color. """
 self.pieces = ['b', 'r']
 self.my_piece = random.choice(self.pieces)
 self.opp = self.pieces[0] if self.my_piece == self.pieces[1] else self.pieces[1]
 self.board = [[' ' for _ in range(5)] for _ in range(5)]

 def opponent_move(self, move):
 """ Handle opponent's move and update the board accordingly. """
 if len(move) > 1:
 # Move phase
 src_row, src_col = move[1]
 row, col = move[0]
 if self.board[src_row][src_col] != self.opp:
 raise ValueError("Invalid move: No opponent piece at the source.")
 if abs(src_row - row) > 1 or abs(src_col - col) > 1:
 raise ValueError("Invalid move: Can only move to an adjacent space.")
 if self.board[row][col] != ' ':
 raise ValueError("Invalid move: Destination must be empty.")
 self.board[src_row][src_col] = ' '
 self.board[row][col] = self.opp
 else:
 # Drop phase
 row, col = move[0]
 if self.board[row][col] != ' ':
 raise ValueError("Invalid move: Destination must be empty.")
 self.board[row][col] = self.opp

 def place_piece(self, move, piece):
 """ Place piece on the board based on the move list. """
 if len(move) == 1:
 row, col = move[0]
 else:
 row, col = move[0]
 src_row, src_col = move[1]
 self.board[src_row][src_col] = ' ' # Clear the source position

 self.board[row][col] = piece

 def print_board(self):
 """ Formatted printing for the board """
 for row in self.board:
 print(' '.join(row))
 print()

 def make_move(self, state):
 """ Implements the minimax algorithm to select the best move. """
 best_move = None
 best_score = float('-inf')
 for new_state, move in self.possible_moves(state, self.count_markers(state) < 8):
 score = self.min_value(new_state, 1)
 if score > best_score:
 best_score = score
 best_move = move
 return best_move

 def min_value(self, state, depth):
 """ Recursively calculate the minimum value for minimax. """
 if depth == 3 or self.game_value(state):
 return self.evaluate_state(state)
 min_val = float('inf')
 for new_state, _ in self.possible_moves(state, False):
 min_val = min(min_val, self.max_value(new_state, depth + 1))
 return min_val

 def max_value(self, state, depth):
 """ Recursively calculate the maximum value for minimax. """
 if depth == 3 or self.game_value(state):
 return self.evaluate_state(state)
 max_val = float('-inf')
 for new_state, _ in self.possible_moves(state, False):
 max_val = max(max_val, self.min_value(new_state, depth + 1))
 return max_val

 def possible_moves(self, state, drop_phase):
 """ Generate all possible valid moves from the current state. """
 moves = []
 if drop_phase:
 for i in range(5):
 for j in range(5):
 if state[i][j] == ' ':
 new_state = [row[:] for row in state]
 new_state[i][j] = self.my_piece
 moves.append((new_state, [(i, j)]))
 else:
 for i in range(5):
 for j in range(5):
 if state[i][j] == self.my_piece:
 for di in [-1, 0, 1]:
 for dj in [-1, 0, 1]:
 if 0 <= i + di < 5 and 0 <= j + dj < 5 and state[i + di][j + dj] == ' ':
 new_state = [row[:] for row in state]
 new_state[i][j] = ' '
 new_state[i + di][j + dj] = self.my_piece
 moves.append((new_state, [(i + di, j + dj), (i, j)]))
 return moves

 def count_markers(self, state):
 """ Counts the total markers on the board to determine if it's still drop phase. """
 return sum(row.count(self.my_piece) + row.count(self.opp) for row in state)

 def game_value(self, state):
 """ Checks if there's a winning condition on the board. """
 # Check horizontal and vertical lines
 for line in state + list(zip(*state)):
 if ' '.join(line).count(self.my_piece * 4) > 0:
 return 1
 if ' '.join(line).count(self.opp * 4) > 0:
 return -1
 # Check diagonals
 for i in range(2):
 diag1 = [state[x][x + i] for x in range(5 - i)]
 diag2 = [state[x + i][x] for x in range(5 - i)]
 diag3 = [state[x][4 - x - i] for x in range(5 - i)]
 diag4 = [state[x + i][4 - x] for x in range(5 - i)]
 for diag in [diag1, diag2, diag3, diag4]:
 if ' '.join(diag).count(self.my_piece * 4) > 0:
 return 1
 if ' '.join(diag).count(self.opp * 4) > 0:
 return -1
 return 0 # No winner yet

 def evaluate_state(self, state):
 """ Evaluate the board state for non-terminal conditions. """
 return random.randint(-10, 10) # Simplistic evaluation function for demonstration

def main():
 ai = TeekoPlayer()
 print("Welcome to Teeko")
 ai.print_board()

 turn = 0 # Alternating turns: 0 -> AI, 1 -> opponent
 while not ai.game_value(ai.board):
 if turn == 0:
 print("AI's turn")
 move = ai.make_move(ai.board)
 ai.place_piece(move, ai.my_piece)
 else:
 print("Opponent's turn")
 move = ai.make_move(ai.board) # This is a placeholder. Replace it with actual opponent logic.
 ai.place_piece(move, ai.opp)
 ai.print_board()
 turn = 1 - turn

 result = ai.game_value(ai.board)
 if result == 1:
 print("AI wins!")
 elif result == -1:
 print("Opponent wins!")
 else:
 print("Draw!")

if __name__ == "__main__":
 main()

