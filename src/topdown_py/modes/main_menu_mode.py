from enum import Enum
import pygame
from pygame.constants import K_DOWN, K_UP
from typing_extensions import override
from topdown_py.helpers.config import game_config
from topdown_py.modes.base_mode import BaseMode

class MainMenuItems(Enum):
    CONTINUE = 0
    NEW_GAME = 1
    LOAD_GAME = 2
    SETTINGS = 3
    QUIT = 4

class _MainMenuMode(BaseMode):
    def __init__(self) -> None:
        super().__init__()
        self.menu_items: list[MainMenuItems] = [MainMenuItems.CONTINUE, MainMenuItems.NEW_GAME, MainMenuItems.LOAD_GAME, MainMenuItems.SETTINGS, MainMenuItems.QUIT]
        self.selected_item: MainMenuItems = MainMenuItems.NEW_GAME

    @override
    def update(self, screen: pygame.Surface):
        pressed_keys = pygame.key.get_pressed()

        menu_index = self.menu_items.index(self.selected_item) - 1

        if pressed_keys[K_UP]:
            if menu_index is 0:
                self.selected_item = self.menu_items[len(self.menu_items) - 1]
            else:
                self.selected_item = self.menu_items[menu_index - 1]
        elif pressed_keys[K_DOWN]:
            if menu_index is len(self.menu_items) - 1:
                self.selected_item = self.menu_items[0]
            else:
                self.selected_item = self.menu_items[menu_index + 1]


    @override
    def preload(self, screen: pygame.Surface):
        dot = pygame.draw.circle(
            screen,
            (0, 0, 255),
            (game_config.window_width / 2, game_config.window_height / 2),
            50,
        )


main_menu_mode = _MainMenuMode()
