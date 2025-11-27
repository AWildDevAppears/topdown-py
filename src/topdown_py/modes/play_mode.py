from typing import Callable, override

import pygame
from pygame.constants import K_DOWN, K_LEFT, K_RIGHT, K_UP
from topdown_py.helpers.config import game_config
from topdown_py.modes.base_mode import BaseMode
from topdown_py.modes.game_modes import GameMode
from topdown_py.pawns.PlayerPawn import PlayerPawn


class _PlayMode(BaseMode):
    def __init__(self) -> None:
        super().__init__()
        self.player_pawn = PlayerPawn()

    @override
    def preload(self, screen: pygame.Surface, navigator: Callable[[GameMode], None]):
        _ = screen.blit(
            self.player_pawn.surf,
            (
                (game_config.window_width - self.player_pawn.surf.get_width()) / 2,
                (game_config.window_height - self.player_pawn.surf.get_height()) / 2,
            ),
        )
        pygame.display.flip()
        pass

    @override
    def update(self, screen: pygame.Surface):
        # _ = screen.blit(player_controller.player_pawn.surf, (0,0))
        # pygame.display.flip()
        pressed_keys = pygame.key.get_pressed()

        self.player_pawn.update(pressed_keys)

        # Clear
        _ = screen.fill((255, 255, 255))

        self.player_pawn.draw(screen)

    @override
    def event_handler(self, event: pygame.Event) -> bool:
        return super().event_handler(event)


play_mode = _PlayMode()
