import pygame
import random

class Orange:
    def __init__(self, screen_width, screen_height):
        self.original_image = pygame.image.load("orange.png").convert_alpha()
        self.image = pygame.transform.scale(self.original_image, (65, 65))
        self.rect = self.image.get_rect()

        x = random.randint(0, screen_width - self.rect.width)
        y = -random.randint(20, 300)
        self.rect.topleft = (x, y)
        self.speed = random.randint(2, 4)
        self.clicked = False

    def update(self):
        if not self.clicked:
            self.rect.y += self.speed

    def draw(self, screen):
        if not self.clicked:
            screen.blit(self.image, self.rect)

    def is_clicked(self, pos):
        if self.rect.collidepoint(pos) and not self.clicked:
            self.clicked = True
            return True
        return False
