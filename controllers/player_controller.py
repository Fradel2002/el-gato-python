import random
import threading
from time import sleep
from datetime import datetime
from core.db import DataBase
from schemas.exceptions import InputsEmptyException, UserNameInvalidException, UserExistsException, UserNotFoundException
from schemas.player import CreatePlayerDTO, LoginAppDTO
from models.player_model import PlayerModel

class PlayerController:
    ID_ITEM = 1
    def __init__(self, database: DataBase):
        self.DB = database
        self.players_game = {}

        # Estados
        self.loadding = False

    def get_loadding(self):
        return self.loadding

    def set_loadding(self):
        self.loadding = True

    def finish_loadding(self):
        self.loadding = False

    def set_players(self, data_player_one, data_player_two):
        self.players_game['player_1'] = data_player_one
        self.players_game['player_2'] = data_player_two

        return {
            "message": "Datos establecidos."
        }

    def login(self, players: LoginAppDTO, on_result):
        """
            Inicia sesión en la app para jugar. Al iniciar sesión si es primera vez el nombre de jugador se creará.
            Un jugador podrá ver su historial siempre y cuando no haya cerrado el juego porque se perderá dicho historial.
        """
        if players.name_player_one == "" or players.name_player_two == "":
            raise InputsEmptyException()
        if not players.name_player_one.isalpha() or not players.name_player_two.isalpha():
            raise UserNameInvalidException()

        self.set_loadding()

        player_one = CreatePlayerDTO(name_player=players.name_player_one)
        player_one_data = self.create_user(player_one)

        player_two = CreatePlayerDTO(name_player=players.name_player_two)
        player_two_data = self.create_user(player_two)

        def request():
            # Simulamos consulta al servidor
            sleep(random.randint(1, 3))

            # "Respuesta del servidor"
            result = { "success": True, "player_1": player_one_data, "player_2": player_two_data, }

            # Entregamos la respuesta
            on_result(result)

        thread = threading.Thread(target=request, daemon=True)
        thread.start()

    def create_user(self, user: CreatePlayerDTO) -> PlayerModel:
        """Creamos un nuevo jugador."""
        try:
            if user.name_player == "":
                raise InputsEmptyException()

            if not user.name_player.isalpha():
                raise UserNameInvalidException()

            existing_user = self.DB.search_by_name_player(user.name_player)

            if existing_user is not None:
                return existing_user

            # Creamos el objeto para agregarlo a la DDBB.
            obj = PlayerModel(
                id_item=self.ID_ITEM,
                name_player=user.name_player,
                victories=0,
                deaths=0,
                sec_create=datetime.now(),
                sec_update=None
            )
            result = self.DB.save(obj)

            self.ID_ITEM += 1

            return result

        except (UserExistsException, UserNotFoundException, InputsEmptyException, UserNameInvalidException):
            raise

        except ValueError:
            raise UserNameInvalidException()

    def get_all_players(self):
        return self.DB.get_players()

    def get_players_in_game(self):
        return self.players_game

    def get_turn_and_player_current(self, current_turn: str) -> str:
        data_player_one = self.get_players_in_game()["player_1"]
        data_player_two = self.get_players_in_game()["player_2"]

        if data_player_one.get_sign_player_in_game() == current_turn:
            return f"{data_player_one.get_sign_player_in_game()} | {data_player_one.get_name_player()}"

        return f"{data_player_two.get_sign_player_in_game()} | {data_player_two.get_name_player()}"
