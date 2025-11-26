from typing import Callable, override

import pygame
from topdown_py.modes.base_mode import BaseMode
from topdown_py.modes.game_modes import GameMode


class _PlayMode(BaseMode):
    def __init__(self) -> None:
        super().__init__()

    @override
    def preload(self, screen: pygame.Surface, navigator: Callable[[GameMode], None]):
        return super().preload(screen, navigator)

    @override
    def update(self, screen: pygame.Surface):
        return super().update(screen)

    @override
    def event_handler(self, event: pygame.Event) -> bool:
        return super().event_handler(event)

play_mode = _PlayMode()
