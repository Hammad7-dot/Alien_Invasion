import pygame
from pygame.sprite import Sprite

class Alien(Sprite):

    def __init__(self, ai_settings, screen):
        super().__init__()
        self.screen = screen
        self.ai_settings = ai_settings

        # Load alien image
        self.image = pygame.image.load('images/alien.png')
        self.rect = self.image.get_rect()

        # Start near top-left
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        # Store exact position
        self.x = float(self.rect.x)

    def check_edges(self):
        """Return True if alien hits screen edge."""
        screen_rect = self.screen.get_rect()
        return self.rect.right >= screen_rect.right or self.rect.left <= 0

    def update(self):
        """Move alien left or right."""
        self.x += (self.ai_settings.alien_speed_factor *
                   self.ai_settings.fleet_direction)
        self.rect.x = self.x