# pipe.py
# pyrefly: ignore [missing-import]
import pygame
import random
from settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT, GROUND_HEIGHT, GAME_SPEED,
    PIPE_GAP, MIN_PIPE_HEIGHT, MAX_PIPE_HEIGHT
)
from assets_generator import generate_pipe_surface

class Pipe(pygame.sprite.Sprite):
    def __init__(self, x, height, is_top=False):
        super().__init__()
        self.is_top = is_top
        self.width = 72 # Sabit boru genişliği (retro estetik için ideal)
        
        # Prosedürel boru görselini oluştur
        self.image = generate_pipe_surface(self.width, height, is_top)
        
        # Konumlandırma
        if is_top:
            self.rect = self.image.get_rect(topleft=(x, 0))
        else:
            self.rect = self.image.get_rect(bottomleft=(x, SCREEN_HEIGHT - GROUND_HEIGHT))
            
        # Piksel bazlı çarpışma için maske üret
        self.mask = pygame.mask.from_surface(self.image)
        
        # Skor kontrolü için bayrak (yalnızca üst borular için kontrol edilmesi yeterlidir)
        self.passed = False

    def update(self, game_state="PLAYING"):
        """Boruyu sola kaydırır, ekrandan çıktıysa yok eder."""
        if game_state == "PLAYING":
            self.rect.x -= GAME_SPEED
            if self.rect.right < 0:
                self.kill()

def spawn_pipe_pair(x_pos):
    """Rastgele yüksekliklerde üst ve alt boru çifti oluşturur."""
    # Toplam boru yüksekliği aralığı settings'den hesaplanır
    top_height = random.randint(MIN_PIPE_HEIGHT, MAX_PIPE_HEIGHT)
    bottom_height = SCREEN_HEIGHT - GROUND_HEIGHT - top_height - PIPE_GAP
    
    top_pipe = Pipe(x_pos, top_height, is_top=True)
    bottom_pipe = Pipe(x_pos, bottom_height, is_top=False)
    
    return top_pipe, bottom_pipe
