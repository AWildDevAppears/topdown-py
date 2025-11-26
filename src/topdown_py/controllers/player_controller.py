import pygame


class _PlayerController():
    def __init__(self) -> None:
        self.x: int  = 0
        self.y: int = 0

        self._base_speed: int = 3
        self.speed: int = self._base_speed

        self.player_pawn: pygame.Rect = pygame.Rect((self.x, self.y), (64, 64))

    def set_location(self, x: int, y: int):
        self.x = x
        self.y = y

        self.player_pawn.move_ip(self.x, self.y)

    def move_left(self):
        self.x -= self.speed
        self.player_pawn.move_ip(self.x, self.y)

    def move_right(self):
        self.x += self.speed
        self.player_pawn.move_ip(self.x, self.y)

    def move_up(self):
        self.y -= self.speed
        self.player_pawn.move_ip(self.x, self.y)

    def move_down(self):
        self.y += self.speed
        self.player_pawn.move_ip(self.x, self.y)


player_controller = _PlayerController()
