# scroller.py
# pyrefly: ignore [missing-import]
import pygame
from settings import SCREEN_HEIGHT, GROUND_HEIGHT, GAME_SPEED

class Ground:
    def __init__(self, surface):
        self.surface = surface
        self.x = 0
        self.y = SCREEN_HEIGHT - GROUND_HEIGHT
        self.width = self.surface.get_width()

    def update(self, game_state="PLAYING"):
        """Oyun oynanırken veya başlangıç ekranındayken zemini sola kaydırır."""
        if game_state in ("START", "PLAYING"):
            self.x -= GAME_SPEED
            # Desen genişliği (48 piksel) sınırına ulaşıldığında sıfırla (kesintisiz döngü)
            if self.x <= -48:
                self.x = 0

    def draw(self, screen):
        """Zemini ekrana çizer."""
        screen.blit(self.surface, (self.x, self.y))
