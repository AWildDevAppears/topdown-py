from typing import Callable
import pygame

from topdown_py.modes.game_modes import GameMode


class BaseMode():
    def update(self, screen: pygame.Surface):
        pass

    def preload(self, screen: pygame.Surface, navigator: Callable[[GameMode], None]):
        pass

    def event_handler(self, event: pygame.Event) -> bool:
        return True
