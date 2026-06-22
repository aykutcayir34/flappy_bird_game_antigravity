# settings.py
# Oyun ayarları ve sabit değerler

SCREEN_WIDTH = 400
SCREEN_HEIGHT = 600
FPS = 60

# Renkler (RGB)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
SKY_BLUE = (113, 197, 207)
GRASS_GREEN = (115, 191, 46)
SOIL_BROWN = (222, 216, 149)
PIPE_GREEN = (115, 191, 46)
DARK_PIPE_GREEN = (83, 128, 32)
DARK_GRAY = (50, 50, 50)
GOLD = (255, 215, 0)
SILVER = (192, 192, 192)
BRONZE = (205, 127, 50)
PLATINUM = (229, 228, 226)

# Kuş Mekanikleri
BIRD_START_X = 100
BIRD_START_Y = 250
GRAVITY = 0.4
JUMP_STRENGTH = -7.0
TERMINAL_VELOCITY = 10.0
BIRD_ANIMATION_SPEED = 0.15  # Frame başına kanat çırpma hızı
ROTATION_SPEED = 3.0          # Kuşun dönme hızı çarpanı

# Zemin ve Arka Plan
GROUND_HEIGHT = 100
GAME_SPEED = 3                # Boruların ve zeminin kayma hızı

# Boru Ayarları
PIPE_GAP = 135                # Alt ve üst boru arasındaki dikey boşluk (pixel)
PIPE_SPAWN_FREQUENCY = 1500   # Boruların çıkma sıklığı (milisaniye cinsinden)
MIN_PIPE_HEIGHT = 50          # Borunun minimum uzunluğu
MAX_PIPE_HEIGHT = SCREEN_HEIGHT - GROUND_HEIGHT - PIPE_GAP - MIN_PIPE_HEIGHT

# Kayıt Dosyası
HIGH_SCORE_FILE = "highscore.txt"
