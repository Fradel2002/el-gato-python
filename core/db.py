from models.player_model import PlayerModel
from schemas.exceptions import UserExistsException, UserNotFoundException

class DataBase:
    def __init__(self):
        self.DDBB: list = []

    def save(self, user: PlayerModel) -> PlayerModel:
        """Guardar un nuevo jugador"""

        # Verificamos que no exista el usuario
        for obj_user in self.DDBB:
            if obj_user.name_player == user.name_player:
                raise UserExistsException(f"El jugador {str(user.name_player).title()} ya existe. Intente con otro nombre.")

        # Guardamos al jugador
        self.DDBB.append(user)

        # Retornamos el jugador creado.
        return user

    def delete(self, id_item: int) -> None:
        for obj_user in self.DDBB:
            if obj_user.id_item == id_item:
                self.DDBB.remove(obj_user)

    def update(self, user: PlayerModel) -> PlayerModel:
        for obj_user in self.DDBB:
            if obj_user.id_item == user.id_item:
                obj_user.name_player = user.name_player
                obj_user.victories = user.victories
                obj_user.deaths = user.deaths
                obj_user.sec_update = user.sec_update

                return obj_user
        else:
            raise UserNotFoundException(f"No se encontró al jugador {user.name_player} en la base de datos.")

    def get_players(self):
        return self.DDBB

    def search_by_name_player(self, name_player: str):
        for player in self.DDBB:
            if str(player.name_player).title() == name_player.title():
                return player
        return None
