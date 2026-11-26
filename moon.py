import pygame

class Moon:
    """A class to manage the moon."""

    def __init__(self, ai_game):
        """Initialize the moon and set its starting position."""
        self.screen = ai_game.screen
        self.screen_rect = ai_game.screen.get_rect()

        # Load the moon image and get its rect.
        self.image = pygame.image.load('images/moon.png')
        self.rect = self.image.get_rect()
        
        # Place the moon in the top right corner of the screen.
        self.width, self.height = self.rect.size
        self.x = ai_game.settings.screen_width - 2 * self.width
        self.y = self.height
        self.rect.center = (self.x, self.y)

    def blitme(self):
        """Draw the moon at its current location."""
        self.screen.blit(self.image, self.rect)