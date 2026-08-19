from schemas.player import CreateHistoryDTO

class History:
    """
        Historial de cada jugador.
    """
    def __init__(self, game_number, name_opponent, sign, result, moves, moves_opponent, winning_line=None):
        self.game_number = game_number # Número de partida ("id" de cada partida)
        self.name_opponent = name_opponent # Contra quién jugó
        self.sign = sign # "X" u "O"
        self.result = result # "victoria", "derrota" o "empate"
        self.moves = moves # Posiciones que jugó
        self.moves_opponent = moves_opponent # Posiciones del oponente
        self.winning_line = winning_line # Línea que jugó, ganó y pintó el juego, por ejemplo: [0, 4, 8]

class PlayerModel:
    def __init__(self, id_item, name_player, victories, deaths, sec_create, sec_update = None):
        """
            Modelo de jugador. \n
            \t Aclaración: En este modelo hay campos que no pertenecen a este tipo de modelo. Por ejemplo:\n
            \t id_item, sec_create, sec_update.\n\n
            He decidido incorporarlos aquí porque no cuento con una base de datos.
        """
        # Attributes
        self.id_item = id_item # No pertence a este tipo de modelo
        self.name_player = name_player
        self.victories = victories
        self.deaths = deaths
        self.sign_player_in_game = "" # Signo [ "X", "O" ]
        self.moves_in_game = []
        self.moves_opponent = []
        self.history_game = []

        # Auditory
        self.sec_create = sec_create # No pertence a este tipo de modelo
        self.sec_update = sec_update # No pertence a este tipo de modelo

    def add_new_history(self, history: CreateHistoryDTO):
        new_history = History(
            game_number=history.game_number,
            name_opponent=history.name_opponent,
            sign=history.sign,
            result=history.result,
            moves=history.moves,
            moves_opponent=history.moves_opponent,
            winning_line=history.winning_line
        )
        self.history_game.append(new_history)

    def get_name_player(self):
        return self.name_player
    def set_sign_player_in_game(self, sign_value):
        self.sign_player_in_game = sign_value
    def get_sign_player_in_game(self):
        return self.sign_player_in_game
