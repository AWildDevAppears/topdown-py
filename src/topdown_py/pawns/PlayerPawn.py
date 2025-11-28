from pygame.key import ScancodeWrapper
from pygame.math import Vector2
from typing_extensions import override
import pygame

from topdown_py.helpers.config import game_config

def _is_action_called(command: str, pressed_keys: ScancodeWrapper):
    if not command in game_config.keybinds:
        return False

    keys = game_config.keybinds[command]

    for key in keys:
        code = pygame.key.key_code(key)

        if pressed_keys[code]:
            return True
    return False

class PlayerPawn(pygame.sprite.Sprite):
    def __init__(self) -> None:
        super(PlayerPawn, self).__init__()
        self.surf: pygame.Surface = pygame.Surface((75, 75))
        _ = self.surf.fill((0, 0, 0))
        self.rect: pygame.Rect = self.surf.get_rect()
        self.pos: Vector2 = Vector2(self.rect.center)
        self.speed: int = 300
        self.clock: pygame.Clock = pygame.Clock()


    @override
    def update(self, pressed_keys: ScancodeWrapper):
        fps_normal = self.clock.tick() * 0.001

        _ = _is_action_called("move_right", pressed_keys)

        direction: Vector2 = Vector2(
            _is_action_called("move_right", pressed_keys) - _is_action_called("move_left", pressed_keys),
            _is_action_called("move_down", pressed_keys) - _is_action_called("move_up", pressed_keys))

        if direction.length() > 0:
            direction = direction.normalize()

        move_speed = direction * self.speed
        self.pos += move_speed * fps_normal
        self.rect.center = round(self.pos.x), round(self.pos.y)


    def draw(self, surface: pygame.Surface):
        self.rect.clamp_ip(surface.get_rect())
        surface.blit(self.surf, self.rect)
