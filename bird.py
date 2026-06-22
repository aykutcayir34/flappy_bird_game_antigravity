# bird.py
# pyrefly: ignore [missing-import]
import pygame
from settings import (
    BIRD_START_X, BIRD_START_Y, GRAVITY, JUMP_STRENGTH,
    TERMINAL_VELOCITY, BIRD_ANIMATION_SPEED, SCREEN_HEIGHT, GROUND_HEIGHT
)

class Bird(pygame.sprite.Sprite):
    def __init__(self, frames):
        super().__init__()
        self.frames = frames
        self.frame_index = 0
        
        # Orijinal (düz) resim ve sınır kutusu
        self.image = self.frames[self.frame_index]
        self.rect = self.image.get_rect(topleft=(BIRD_START_X, BIRD_START_Y))
        
        # Hassas konum için float türünde y koordinatı
        self.y = float(self.rect.y)
        self.velocity = 0.0
        self.angle = 0.0
        
        # Animasyon zamanlayıcısı
        self.anim_timer = 0.0
        
        # Rotasyon uygulanmış görsel, sınır kutusu ve maske (Çarpışmalar için)
        self.rotated_image = self.image
        self.rotated_rect = self.rect.copy()
        self.mask = pygame.mask.from_surface(self.rotated_image)
        
        self.is_alive = True

    def jump(self):
        """Kuşu yukarı doğru ivmelendirir ve açısını yukarı çevirir."""
        if not self.is_alive:
            return
        self.velocity = JUMP_STRENGTH
        self.angle = 30.0 # Zıplama anında yukarı bak

    def update(self, game_state="PLAYING"):
        """Fizik kurallarını ve animasyon karelerini günceller."""
        if game_state == "PLAYING" or game_state == "COLLIDED":
            # Yerçekimi uygula
            self.velocity += GRAVITY
            if self.velocity > TERMINAL_VELOCITY:
                self.velocity = TERMINAL_VELOCITY
                
            self.y += self.velocity
            self.rect.y = int(self.y)
            
        # Zemin sınırını kontrol et (main.py'de de kontrol edilecek ama burada koruma amaçlı)
        max_y = SCREEN_HEIGHT - GROUND_HEIGHT - self.rect.height
        if self.rect.y > max_y:
            self.rect.y = max_y
            self.y = float(max_y)
            self.velocity = 0.0
            
        # Tavan sınırı (Kuş üstten çıkamaz ama çarpıp düşebilir)
        if self.rect.y < 0:
            self.rect.y = 0
            self.y = 0.0
            self.velocity = 0.5  # Tavana çarpınca hafifçe aşağı düşsün

        # Animasyon güncelleme (Kanat çırpma)
        # Sadece hayattayken ve oyun oynanırken kanat çırpar
        if self.is_alive and game_state in ("START", "PLAYING"):
            self.anim_timer += BIRD_ANIMATION_SPEED
            self.frame_index = int(self.anim_timer) % len(self.frames)
            self.image = self.frames[self.frame_index]
        elif not self.is_alive:
            # Öldüyse kanat çırpmaz, süzülme/sabit karesinde kalır
            self.image = self.frames[1] # Düz duruş karesi

        # Açı/Rotasyon güncelleme
        if game_state in ("PLAYING", "COLLIDED"):
            # Aşağı düşüyorsa burnunu aşağı doğru dik
            if self.velocity > 3.0:
                self.angle = max(-90.0, self.angle - 6.0)
            else:
                # Yukarı ivmeleniyorsa hızlıca yukarı açısına dön
                self.angle = min(30.0, self.angle + 10.0)
        elif game_state == "START":
            # Başlangıç ekranında havada asılı kalma süzülmesi
            self.angle = 0.0

        # Görseli döndür ve maskeyi güncelle
        self.rotated_image = pygame.transform.rotate(self.image, self.angle)
        self.rotated_rect = self.rotated_image.get_rect(center=self.rect.center)
        self.mask = pygame.mask.from_surface(self.rotated_image)

    def draw(self, screen):
        """Kuşu döndürülmüş görseliyle ekrana çizer."""
        screen.blit(self.rotated_image, self.rotated_rect)
