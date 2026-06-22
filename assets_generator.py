# assets_generator.py
# pyrefly: ignore [missing-import]
import pygame
# pyrefly: ignore [missing-import]
import numpy as np
import math
from settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT, GROUND_HEIGHT,
    SKY_BLUE, GRASS_GREEN, SOIL_BROWN, PIPE_GREEN, DARK_PIPE_GREEN,
    WHITE, BLACK, GOLD, SILVER, BRONZE, PLATINUM
)

def make_sound(wave_data, sample_rate=44100):
    """Numpy dizisinden 16-bit stereo pygame.mixer.Sound nesnesi oluşturur."""
    # Sinyali [-1.0, 1.0] aralığına sınırla
    wave_data = np.clip(wave_data, -1.0, 1.0)
    # 16-bit PCM'e dönüştür
    pcm = (wave_data * 32767).astype(np.int16)
    # Stereo yapmak için kanalı kopyala (uyumluluk için)
    stereo_pcm = np.column_stack((pcm, pcm))
    return pygame.mixer.Sound(buffer=stereo_pcm)

def generate_sounds():
    """Tüm oyun ses efektlerini prosedürel olarak sentezler."""
    sample_rate = 44100
    
    # 1. Zıplama Sesi (Jump / Wing) - Yükselen frekanslı sinüs
    duration_jump = 0.12
    t_jump = np.linspace(0, duration_jump, int(sample_rate * duration_jump), endpoint=False)
    freq_jump = np.linspace(250, 750, len(t_jump))
    wave_jump = np.sin(2 * np.pi * freq_jump * t_jump)
    envelope_jump = np.exp(-6 * t_jump)
    sound_jump = make_sound(wave_jump * envelope_jump * 0.4)
    
    # 2. Puan Sesi (Point / Score) - Retro çift ton (C6 -> E6 bip sesi)
    dur_p1, dur_p2 = 0.08, 0.16
    t_p1 = np.linspace(0, dur_p1, int(sample_rate * dur_p1), endpoint=False)
    t_p2 = np.linspace(0, dur_p2, int(sample_rate * dur_p2), endpoint=False)
    wave_p1 = np.sin(2 * np.pi * 950 * t_p1)
    wave_p2 = np.sin(2 * np.pi * 1320 * t_p2)
    # Puan sesini birleştir
    wave_score = np.concatenate([wave_p1, wave_p2])
    decay_score = np.ones_like(wave_score)
    decay_score[-800:] = np.linspace(1.0, 0.0, 800)
    sound_score = make_sound(wave_score * decay_score * 0.3)
    
    # 3. Çarpışma Sesi (Hit) - Gürültülü ve sert frekans düşüşü
    duration_hit = 0.25
    t_hit = np.linspace(0, duration_hit, int(sample_rate * duration_hit), endpoint=False)
    freq_hit = np.linspace(400, 80, len(t_hit))
    wave_hit = np.sin(2 * np.pi * freq_hit * t_hit)
    noise_hit = np.random.uniform(-0.5, 0.5, len(t_hit))
    wave_hit_mixed = wave_hit * 0.6 + noise_hit * 0.4
    envelope_hit = np.exp(-8 * t_hit)
    sound_hit = make_sound(wave_hit_mixed * envelope_hit * 0.6)
    
    # 4. Düşüş/Ölüm Sesi (Die) - Yere çakılma/frekans çöküşü
    duration_die = 0.4
    t_die = np.linspace(0, duration_die, int(sample_rate * duration_die), endpoint=False)
    freq_die = np.linspace(180, 40, len(t_die))
    wave_die = np.sin(2 * np.pi * freq_die * t_die)
    envelope_die = np.exp(-4 * t_die)
    sound_die = make_sound(wave_die * envelope_die * 0.5)
    
    return {
        "jump": sound_jump,
        "score": sound_score,
        "hit": sound_hit,
        "die": sound_die
    }

def generate_bird_frames():
    """Kuşun 3 farklı kanat çırpma karesini (Yukarı, Düz, Aşağı) çizer."""
    frames = []
    width, height = 34, 24
    
    # Kanat yükseklikleri: 1 = Yukarı, 0 = Düz, -1 = Aşağı
    wing_states = [6, 0, -6]
    
    for wing_y_offset in wing_states:
        # Şeffaf yüzey oluştur
        surf = pygame.Surface((width, height), pygame.SRCALPHA)
        
        # 1. Gövde (Sarı Elips)
        pygame.draw.ellipse(surf, (247, 182, 0), (2, 2, 26, 20)) # İç sarı
        pygame.draw.ellipse(surf, BLACK, (2, 2, 26, 20), 2)     # Siyah kenarlık
        
        # 2. Karın (Beyaz Alt Kısım)
        # Karın için gövdenin alt kısmına beyaz bir yay çizeceğiz
        pygame.draw.ellipse(surf, (245, 245, 220), (4, 10, 20, 10))
        pygame.draw.ellipse(surf, BLACK, (4, 10, 20, 10), 2)
        
        # 3. Göz (Beyaz Daire ve Siyah Gözbebeği)
        pygame.draw.circle(surf, WHITE, (20, 7), 5)
        pygame.draw.circle(surf, BLACK, (20, 7), 5, 2)
        pygame.draw.circle(surf, BLACK, (21, 7), 2) # Gözbebeği
        
        # 4. Gaga (Turuncu Üçgen)
        # Noktalar: (25, 8), (33, 12), (25, 16)
        pygame.draw.polygon(surf, (247, 91, 0), [(24, 6), (33, 10), (24, 14)])
        pygame.draw.polygon(surf, BLACK, [(24, 6), (33, 10), (24, 14)], 2)
        # Alt gaga
        pygame.draw.polygon(surf, (220, 70, 0), [(22, 12), (31, 13), (22, 16)])
        pygame.draw.polygon(surf, BLACK, [(22, 12), (31, 13), (22, 16)], 2)
        
        # 5. Kanat (Beyaz/Sarı) - Kanat çırpma animasyonuna göre konumu değişir
        # Kanat koordinatları
        wing_surf = pygame.Surface((16, 12), pygame.SRCALPHA)
        pygame.draw.ellipse(wing_surf, WHITE, (0, 0, 14, 10))
        pygame.draw.ellipse(wing_surf, BLACK, (0, 0, 14, 10), 2)
        
        # Kanadı kuşa bindir
        wing_x = 6
        wing_y = 6 + wing_y_offset // 2
        surf.blit(wing_surf, (wing_x, wing_y))
        
        frames.append(surf)
        
    return frames

def generate_pipe_surface(width, height, is_top=False):
    """Belirtilen boyutta gölgelendirmeli ve kenarlıklı dikey boru çizer."""
    surf = pygame.Surface((width, height), pygame.SRCALPHA)
    
    # 1. Ana Boru Gövdesi
    body_rect = pygame.Rect(4, 0, width - 8, height)
    if is_top:
        body_rect.height -= 24 # Kapak için pay bırak
    else:
        body_rect.y += 24      # Kapak için pay bırak
        body_rect.height -= 24
        
    # Boru İç Dolgusu (Parlak ve koyu yeşil gradyanı)
    pygame.draw.rect(surf, PIPE_GREEN, body_rect)
    # Sol tarafındaki parlak şerit (3D hissi için)
    pygame.draw.rect(surf, (150, 230, 80), (body_rect.x, body_rect.y, 6, body_rect.height))
    # Sağ tarafındaki gölge şeridi
    pygame.draw.rect(surf, DARK_PIPE_GREEN, (body_rect.right - 8, body_rect.y, 8, body_rect.height))
    # Siyah kenarlıklar
    pygame.draw.line(surf, BLACK, (body_rect.x, body_rect.y), (body_rect.x, body_rect.bottom), 2)
    pygame.draw.line(surf, BLACK, (body_rect.right - 1, body_rect.y), (body_rect.right - 1, body_rect.bottom), 2)
    
    # 2. Boru Kapağı (Lip)
    cap_width = width
    cap_height = 24
    cap_x = 0
    cap_y = height - cap_height if is_top else 0
    cap_rect = pygame.Rect(cap_x, cap_y, cap_width, cap_height)
    
    # Kapak İç Dolgusu
    pygame.draw.rect(surf, PIPE_GREEN, cap_rect)
    # Sol parlaklık
    pygame.draw.rect(surf, (150, 230, 80), (cap_rect.x, cap_rect.y, 8, cap_rect.height))
    # Sağ gölge
    pygame.draw.rect(surf, DARK_PIPE_GREEN, (cap_rect.right - 10, cap_rect.y, 10, cap_rect.height))
    # Kapak Kenarlığı
    pygame.draw.rect(surf, BLACK, cap_rect, 2)
    
    # Kapak altı/üstü birleşim çizgisi
    if is_top:
        pygame.draw.line(surf, BLACK, (body_rect.x, cap_rect.y), (body_rect.right - 1, cap_rect.y), 2)
    else:
        pygame.draw.line(surf, BLACK, (body_rect.x, cap_rect.bottom - 1), (body_rect.right - 1, cap_rect.bottom - 1), 2)
        
    return surf

def generate_background():
    """Sky gradient, clouds, and city silhouette background."""
    width = SCREEN_WIDTH
    height = SCREEN_HEIGHT - GROUND_HEIGHT
    surf = pygame.Surface((width, height))
    
    # 1. Gökyüzü Gradyanı (Açık mavi -> Tatlı camgöbeği)
    for y in range(height):
        # Gradyan renk hesabı
        r = int(SKY_BLUE[0] + (112 - SKY_BLUE[0]) * (y / height))
        g = int(SKY_BLUE[1] + (216 - SKY_BLUE[1]) * (y / height))
        b = int(SKY_BLUE[2] + (220 - SKY_BLUE[2]) * (y / height))
        pygame.draw.line(surf, (r, g, b), (0, y), (width, y))
        
    # 2. Bulutlar
    # Bulutları düzgün çemberler birleşimi olarak çizelim
    cloud_color = (240, 248, 255, 200) # Şeffafımsı beyaz
    clouds = [(60, 100), (220, 80), (340, 110)]
    for cx, cy in clouds:
        pygame.draw.circle(surf, cloud_color, (cx, cy), 20)
        pygame.draw.circle(surf, cloud_color, (cx - 15, cy + 5), 15)
        pygame.draw.circle(surf, cloud_color, (cx + 15, cy + 5), 15)
        pygame.draw.circle(surf, cloud_color, (cx - 28, cy + 8), 10)
        pygame.draw.circle(surf, cloud_color, (cx + 28, cy + 8), 10)
        # Altını düzleştir
        pygame.draw.rect(surf, cloud_color, (cx - 28, cy, 56, 12))

    # 3. Şehir Silüeti (Parallaks binalar)
    # Binalar koyu yeşil-mavi tonlarında
    city_color = (120, 190, 198)
    buildings = [
        (0, 70), (40, 90), (90, 60), (130, 100), 
        (170, 80), (210, 110), (250, 75), (300, 95), (350, 70)
    ]
    for bx, b_height in buildings:
        b_width = 50
        by = height - b_height
        pygame.draw.rect(surf, city_color, (bx, by, b_width, b_height))
        # Bina kenarlıkları
        pygame.draw.line(surf, (110, 175, 183), (bx, by), (bx, height))
        pygame.draw.line(surf, (110, 175, 183), (bx + b_width, by), (bx + b_width, height))
        pygame.draw.line(surf, (110, 175, 183), (bx, by), (bx + b_width, by))
        
        # Pencereler
        for wx in range(bx + 8, bx + b_width - 8, 12):
            for wy in range(by + 10, height - 10, 16):
                # Bazı pencereleri rastgele sarı yak
                p_color = (255, 255, 200) if (wx + wy) % 7 == 0 else (140, 205, 212)
                pygame.draw.rect(surf, p_color, (wx, wy, 4, 6))

    # Binaların önüne daha koyu çalılıklar
    bush_color = (130, 200, 170)
    for bx in range(0, width + 40, 40):
        pygame.draw.circle(surf, bush_color, (bx, height), 22)
        pygame.draw.circle(surf, bush_color, (bx - 15, height), 17)
        pygame.draw.circle(surf, bush_color, (bx + 15, height), 17)

    return surf

def generate_ground():
    """Scrolling ground surface (wider than screen)."""
    # Kayma efekti için ekran genişliğinden fazla yapıyoruz
    width = SCREEN_WIDTH + 48
    height = GROUND_HEIGHT
    surf = pygame.Surface((width, height))
    
    # 1. Toprak Dolgusu
    surf.fill(SOIL_BROWN)
    
    # 2. Üst Yeşil Çim Şeridi
    pygame.draw.rect(surf, GRASS_GREEN, (0, 0, width, 16))
    # Koyu yeşil alt çizgi
    pygame.draw.rect(surf, (73, 133, 19), (0, 16, width, 4))
    
    # 3. Çim Dişleri (Retro detay)
    # Çimlerin aşağı doğru üçgen çıkıntıları
    tooth_width = 12
    for x in range(0, width, tooth_width):
        pygame.draw.polygon(surf, GRASS_GREEN, [(x, 16), (x + tooth_width // 2, 24), (x + tooth_width, 16)])
        pygame.draw.polygon(surf, (73, 133, 19), [(x, 16), (x + tooth_width // 2, 24), (x + tooth_width, 16)], 1)
        
    # 4. Toprak Desenleri (Eğik kahverengi çizgiler)
    line_color = (210, 200, 130)
    for x in range(-20, width, 24):
        # Toprak içine çapraz retro çizgiler çizer
        pygame.draw.line(surf, line_color, (x, 30), (x + 15, 60), 3)
        pygame.draw.line(surf, line_color, (x + 10, 65), (x + 20, 85), 2)
        
    # Siyah üst sınır çizgisi
    pygame.draw.line(surf, BLACK, (0, 0), (width, 0), 3)
    
    return surf

def generate_medal_surface(medal_type):
    """Draws a nice circular medal based on gold/silver/bronze/platinum."""
    surf = pygame.Surface((44, 44), pygame.SRCALPHA)
    
    if medal_type == "gold":
        color = GOLD
        inner_color = (255, 235, 120)
    elif medal_type == "silver":
        color = SILVER
        inner_color = (220, 220, 220)
    elif medal_type == "bronze":
        color = BRONZE
        inner_color = (225, 167, 100)
    else: # platinum
        color = PLATINUM
        inner_color = WHITE
        
    # Dış Daire (Kenarlık)
    pygame.draw.circle(surf, BLACK, (22, 22), 20)
    # Madalya Rengi
    pygame.draw.circle(surf, color, (22, 22), 18)
    # Parlama Efekti (İç Daire)
    pygame.draw.circle(surf, inner_color, (17, 17), 6)
    # Küçük Süs Çizgileri
    pygame.draw.circle(surf, BLACK, (22, 22), 14, 1)
    
    return surf
