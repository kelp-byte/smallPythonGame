import pygame
import random

class Apple:
    def __init__(self, screen_width, screen_height):
        self.original_image = pygame.image.load("apple.png").convert_alpha()
        self.image = pygame.transform.scale(self.original_image, (110, 110)) #scale
        self.rect = self.image.get_rect() #easier image handling
        x = random.randint(0, screen_width - self.rect.width)
        y = -random.randint(20, 300)
        self.rect.topleft = (x, y)
        self.speed = random.randint(2, 3)
        self.clicked = False

    # handled in-object for modular project structure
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
