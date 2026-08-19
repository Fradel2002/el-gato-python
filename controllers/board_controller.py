import random

class BoardController:
    WINNING_LINES = (
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6),
    )
    def __init__(self):
        self.board = [
            "", "", "",
            "", "", "",
            "", "", ""
        ]
        self.turn = None

    def assign_turn(self):
        """Retorna el turno del jugador."""
        if self.turn is None:
            self.turn = random.choice(("X", "O"))
        return self.turn
    def get_turn(self):
        """Obtiene el turno del jugador."""
        return self.turn
    def next_turn(self):
        """Obtiene el siguiente turno del jugador."""
        self.turn = "O" if self.turn == "X" else "X"
        return self.turn

    def make_move(self, position: int):
        """Realiza el moviento del jugador."""
        if not 0 <= position < 9:
            return False

        if self.board[position] != "":
            return False

        self.board[position] = self.turn

        return True

    def analyze_board(self):
        """Analiza el tablero en cada jugada para verificar que no haya ganadores o empate."""
        for line in self.WINNING_LINES:
            a, b, c = line

            if self.board[a] and self.board[a] == self.board[b] == self.board[c]:
                winner = self.board[a]

                return {
                    "status": "winner",
                    "winner": winner,
                    "loser": "O" if winner == "X" else "X",
                    "line": list(line),
                }

        status = "draw" if all(self.board) else "playing"

        return {
            "status": status,
            "winner": None,
            "loser": None,
            "line": None,
        }

    def reset_round(self):
        """Reinicia los datos de una ronda."""
        self.board = [
            "", "", "",
            "", "", "",
            "", "", ""
        ]
        self.turn = None
