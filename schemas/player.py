from dataclasses import dataclass

@dataclass
class CreateHistoryDTO:
    game_number: int
    name_opponent: str
    sign: str
    result: str
    moves: list[int]
    moves_opponent: list[int]
    winning_line: tuple[int]

@dataclass
class CreatePlayerDTO:
    name_player: str

@dataclass
class LoginAppDTO:
    name_player_one: str
    name_player_two: str
