from typing import Callable
import pygame
from pygame.surface import Surface
from topdown_py.helpers.config import game_config
from topdown_py.helpers.strings import strings
from topdown_py.modes.base_mode import BaseMode
from topdown_py.modes.game_modes import GameMode
from topdown_py.modes.main_menu_mode import main_menu_mode
from topdown_py.modes.play_mode import play_mode


class _GameState:
    def __init__(self) -> None:
        title = strings.get_string("main_menu_game_title")

        _ = pygame.init()

        self.preloaders: list[function] = []
        self.screen: Surface = pygame.display.set_mode(game_config.viewport_size())
        self._updater: Callable[[pygame.Surface], None] = self._base_updater
        self._preloader: Callable[
            [pygame.Surface, Callable[[GameMode], None]], None
        ] = self._base_preloader
        self._event_handler: Callable[[pygame.Event], bool] = self._base_event_handler
        self._mode: GameMode = GameMode.UNSET
        pygame.display.set_caption(title)

        self.change_game_mode(GameMode.MAIN_MENU)

    def change_game_mode(self, mode: GameMode):
        if self._mode is mode:
            return

        self._mode = mode

        if mode is GameMode.MAIN_MENU:
            self._attach_mode(main_menu_mode)
        elif mode is GameMode.PLAY:
            self._attach_mode(play_mode)

        self.preload()

    def run(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type is pygame.QUIT:
                    running = False

                if not self.handle_event(event):
                    running = False

            self.update()
            pygame.display.update()

        pygame.quit()

    def preload(self):
        _ = self.screen.fill((255, 255, 255))
        self._preloader(self.screen, self.change_game_mode)

    def handle_event(self, event: pygame.Event):
        return self._event_handler(event)

    def update(self):
        self._updater(self.screen)

    def _attach_mode(self, mode: BaseMode):
        self._preloader = mode.preload
        self._updater = mode.update
        self._event_handler = mode.event_handler

    def _base_updater(self, _: pygame.Surface):
        pass

    def _base_preloader(
        self, _screen: pygame.Surface, _change_mode: Callable[[GameMode], None]
    ):
        pass

    def _base_event_handler(self, _: pygame.Event) -> bool:
        return True


game_state = _GameState()
