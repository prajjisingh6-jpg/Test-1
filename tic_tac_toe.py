# Tic Tac Toe Game Implementation in Python

class TicTacToe:
    def __init__(self):
        self.board = [' '] * 9  # Initialize a board of 9 spaces
        self.current_player = 'X'  # Starting player

    def print_board(self):
        # Print the board
        for i in range(0, 9, 3):
            print('|'.join(self.board[i:i+3]))
            if i < 6:
                print('-' * 5)

    def check_winner(self):
        # Define winning combinations
        winning_combinations = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8),  # horizontal
            (0, 3, 6), (1, 4, 7), (2, 5, 8),  # vertical
            (0, 4, 8), (2, 4, 6)               # diagonal
        ]
        for combo in winning_combinations:
            if self.board[combo[0]] == self.board[combo[1]] == self.board[combo[2]] != ' ':
                return self.board[combo[0]]  # Return the winner ('X' or 'O')
        if ' ' not in self.board:
            return 'Tie'  # Return tie if no spaces left
        return None  # No winner yet

    def make_move(self, position):
        if self.board[position] == ' ':  # Check if the position is empty
            self.board[position] = self.current_player  # Place the move
            winner = self.check_winner()  # Check for winner
            if winner:
                self.print_board()
                if winner == 'Tie':
                    print("It's a tie!")
                else:
                    print(f'Player {winner} wins!')
                return True  # Game over
            self.current_player = 'O' if self.current_player == 'X' else 'X'  # Switch players
        else:
            print('Position already taken!')
        return False  # Game continues

    def play(self):
        while True:
            self.print_board()  # Display board
            try:
                move = int(input(f'Player {self.current_player}, enter your move (0-8): '))
                if move < 0 or move > 8:
                    print('Invalid move. Try again.')
                    continue
            except ValueError:
                print('Please enter a number between 0 and 8.')
                continue
            if self.make_move(move):
                break  # End game if there's a winner

if __name__ == '__main__':
    game = TicTacToe()  # Create game instance
    game.play()  # Start the game