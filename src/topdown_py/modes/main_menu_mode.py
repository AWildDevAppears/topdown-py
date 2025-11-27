from enum import Enum
from typing import Callable
import pygame
import pygame_gui
from pygame.constants import K_DOWN, K_UP
from pygame_gui.elements.ui_button import UIButton
from typing_extensions import override
from topdown_py.helpers.config import game_config
from topdown_py.helpers.strings import strings
from topdown_py.modes.base_mode import BaseMode
from topdown_py.modes.game_modes import GameMode


class MainMenuItems(Enum):
    CONTINUE = 0
    NEW_GAME = 1
    LOAD_GAME = 2
    SETTINGS = 3
    QUIT = 4


class _MainMenuMode(BaseMode):
    def __init__(self) -> None:
        super().__init__()
        self.menu_items: list[MainMenuItems] = [
            MainMenuItems.CONTINUE,
            MainMenuItems.NEW_GAME,
            MainMenuItems.LOAD_GAME,
            MainMenuItems.SETTINGS,
            MainMenuItems.QUIT,
        ]
        self.selected_item: MainMenuItems = MainMenuItems.NEW_GAME
        self._clock: pygame.Clock = pygame.time.Clock()
        self.manager: pygame_gui.UIManager
        self.navigator: Callable[[GameMode], None]

        # Buttons

        self._continue_button: UIButton
        self._new_game_button: UIButton
        self._load_game_button: UIButton
        self._settings_button: UIButton
        self._quit_button: UIButton

    @override
    def update(self, screen: pygame.Surface):
        time_delta = self._clock.tick(60) / 1000.0
        pressed_keys = pygame.key.get_pressed()

        menu_index = self.menu_items.index(self.selected_item) - 1

        if pressed_keys[K_UP]:
            if menu_index == 0:
                self.selected_item = self.menu_items[len(self.menu_items) - 1]
            else:
                self.selected_item = self.menu_items[menu_index - 1]
        elif pressed_keys[K_DOWN]:
            if menu_index is len(self.menu_items) - 1:
                self.selected_item = self.menu_items[0]
            else:
                self.selected_item = self.menu_items[menu_index + 1]

        self.manager.update(time_delta)
        self.manager.draw_ui(screen)

    @override
    def preload(self, screen: pygame.Surface, navigator: Callable[[GameMode], None]):
        self.manager = pygame_gui.UIManager(
            (game_config.window_width, game_config.window_height)
        )
        self.navigator = navigator

        self._continue_button = pygame_gui.elements.UIButton(
            pygame.Rect((10, 10), (game_config.window_width - 20, 50)),
            strings.get_string("main_menu_new_game_button"),
            self.manager,
        )

        self._new_game_button = pygame_gui.elements.UIButton(
            pygame.Rect((10, 70), (game_config.window_width - 20, 50)),
            strings.get_string("main_menu_new_game_button"),
            self.manager,
        )

        self._load_game_button = pygame_gui.elements.UIButton(
            pygame.Rect((10, 130), (game_config.window_width - 20, 50)),
            strings.get_string("main_menu_load_game_button"),
            self.manager,
        )

        self._settings_button = pygame_gui.elements.UIButton(
            pygame.Rect((10, 190), (game_config.window_width - 20, 50)),
            strings.get_string("main_menu_settings_button"),
            self.manager,
        )

        self._quit_button = pygame_gui.elements.UIButton(
            pygame.Rect((10, 250), (game_config.window_width - 20, 50)),
            strings.get_string("main_menu_exit_game_button"),
            self.manager,
        )

    @override
    def event_handler(self, event: pygame.Event):
        if event.type == pygame_gui.UI_BUTTON_PRESSED:
            if event.ui_element == self._quit_button:
                return False
            elif event.ui_element == self._new_game_button:
                self.navigator(GameMode.PLAY)
            elif event.ui_element == self._continue_button:
                self.navigator(GameMode.PLAY)

        _ = self.manager.process_events(event)
        return True


main_menu_mode = _MainMenuMode()
