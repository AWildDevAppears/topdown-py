from enum import Enum
from typing import Callable
import pygame
from pygame.surface import Surface
from topdown_py.helpers.config import game_config
from topdown_py.helpers.strings import strings
from topdown_py.modes.main_menu_mode import main_menu_mode


class GameMode(Enum):
    UNSET = -1
    MAIN_MENU = 0
    PLAY = 1

class _GameState:
    def __init__(self) -> None:
        title = strings.get_string("main_menu_game_title")

        _ = pygame.init()

        self.preloaders: list[function] = []
        self.screen: Surface = pygame.display.set_mode(game_config.viewport_size())
        self._updater: Callable[[pygame.Surface], None] = self._base_updater
        self._preloader: Callable[[pygame.Surface], None] = self._base_preloader
        self._mode: GameMode = GameMode.UNSET
        pygame.display.set_caption(title)

        self.change_game_mode(GameMode.MAIN_MENU)




    def change_game_mode(self, mode: GameMode):
        if self._mode is mode:
            return

        self._mode = mode

        if mode is GameMode.MAIN_MENU:
            self._preloader = main_menu_mode.preload
            self._updater = main_menu_mode.update
            pass
        elif mode is GameMode.PLAY:
            pass


    def run(self):
        self.preload()

        running = True
        while running:
            for event in pygame.event.get():
                if event.type is pygame.QUIT:
                    running = False

            self.update()
            pygame.display.update()

        pygame.quit()

    def preload(self):
        _ = self.screen.fill((255, 255, 255))
        self._preloader(self.screen)




    def update(self):
        self._updater(self.screen)


    def _base_updater(self, _: pygame.Surface):
        pass

    def _base_preloader(self, _: pygame.Surface):
        pass

game_state = _GameState()
