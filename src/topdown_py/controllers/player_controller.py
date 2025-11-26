class _PlayerController():
    def __init__(self) -> None:
        self.x: int  = 0
        self.y: int = 0

        self._base_speed: int = 3
        self.speed: int = self._base_speed
        pass

    def set_location(self, x: int, y: int):
        self.x = x
        self.y = y

player_controller = _PlayerController()
