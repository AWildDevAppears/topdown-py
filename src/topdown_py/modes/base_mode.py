import pygame


class BaseMode():
    def update(self, screen: pygame.Surface):
        pass

    def preload(self, screen: pygame.Surface):
        pass
