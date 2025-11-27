from pygame.constants import K_DOWN, K_LEFT, K_RIGHT, K_UP
from pygame.key import ScancodeWrapper
from typing_extensions import override
import pygame


class PlayerPawn(pygame.sprite.Sprite):
    def __init__(self) -> None:
        super(PlayerPawn, self).__init__()
        self.surf: pygame.Surface = pygame.Surface((75, 75))
        _ = self.surf.fill((0, 0, 0))
        self.rect: pygame.Rect = self.surf.get_rect()

    @override
    def update(self, pressed_keys: ScancodeWrapper):
        y_move = True
        x_move = True

        # If we have 2 movements that cancel each other out, ignore them
        if (
            pressed_keys[K_UP]
            and pressed_keys[K_DOWN]
            or not pressed_keys[K_UP]
            and not pressed_keys[K_DOWN]
        ):
            y_move = False

        if (
            pressed_keys[K_LEFT]
            and pressed_keys[K_RIGHT]
            or not pressed_keys[K_LEFT]
            and not pressed_keys[K_RIGHT]
        ):
            x_move = False

        if not x_move and not y_move:
            return

        if x_move:
            if pressed_keys[K_LEFT]:
                self.rect.move_ip(-5, 0)
            elif pressed_keys[K_RIGHT]:
                self.rect.move_ip(5, 0)

        if y_move:
            if pressed_keys[K_UP]:
                self.rect.move_ip(0, -5)
            elif pressed_keys[K_DOWN]:
                self.rect.move_ip(0, 5)

    def draw(self, surface: pygame.Surface):
        surface.blit(self.surf, self.rect)
