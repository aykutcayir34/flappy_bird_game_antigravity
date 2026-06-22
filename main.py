# main.py
# pyrefly: ignore [missing-import]
import pygame
import sys
import math
from settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT, GROUND_HEIGHT, FPS,
    PIPE_SPAWN_FREQUENCY, BIRD_START_X, BIRD_START_Y
)
from bird import Bird
from pipe import Pipe, spawn_pipe_pair
from scroller import Ground
from ui_manager import UIManager
import assets_generator
import persistence

class DummySound:
    def play(self):
        pass

def main():
    # 1. Ses mikseri ayarları (Ses gecikmesini önlemek için düşük ara bellek)
    mixer_initialized = False
    try:
        pygame.mixer.pre_init(44100, -16, 2, 512)
        pygame.init()
        pygame.mixer.init(44100, -16, 2, 512)
        mixer_initialized = True
    except pygame.error as e:
        print(f"Ses kartı başlatılamadı ({e}). Oyun sessiz modda çalışacak.")
        pygame.init()  # Diğer modülleri yine de başlat
    
    # 2. Ekran ve Saat
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Flappy Bird Clone")
    clock = pygame.time.Clock()
    
    # 3. Prosedürel Varlıkları Yükle
    print("Varlıklar (grafik ve sesler) prosedürel olarak üretiliyor...")
    if mixer_initialized:
        try:
            sounds = assets_generator.generate_sounds()
        except Exception as e:
            print(f"Ses sentezleme hatası ({e}). Oyun sessiz modda çalışacak.")
            sounds = {name: DummySound() for name in ["jump", "score", "hit", "die"]}
    else:
        sounds = {name: DummySound() for name in ["jump", "score", "hit", "die"]}
        
    bird_frames = assets_generator.generate_bird_frames()
    bg_surface = assets_generator.generate_background()
    ground_surface = assets_generator.generate_ground()
    
    # Modülleri başlat
    ui = UIManager()
    ground = Ground(ground_surface)
    
    # 4. Oyun Değişkenleri
    game_state = "START"  # Durumlar: START, PLAYING, COLLIDED, GAMEOVER
    score = 0
    high_score = persistence.load_high_score()
    
    bird = Bird(bird_frames)
    pipes_group = pygame.sprite.Group()
    
    # Boru üretimi için özel zamanlayıcı
    SPAWNPIPE_EVENT = pygame.USEREVENT + 1
    pygame.time.set_timer(SPAWNPIPE_EVENT, PIPE_SPAWN_FREQUENCY)
    
    # Başlangıç ekranı animasyonu için bob zamanlayıcısı
    bob_timer = 0.0
    
    # Skor güncelleme bayrağı (High score anlık kaydedilsin diye)
    high_score_saved = False

    # 5. Ana Oyun Döngüsü
    running = True
    while running:
        # FPS Kontrolü
        clock.tick(FPS)
        
        # Olay (Event) Döngüsü
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                
            # Tuş Vuruşu / Fare Tıklaması Algılama
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    if game_state == "START":
                        game_state = "PLAYING"
                        bird.jump()
                        sounds["jump"].play()
                    elif game_state == "PLAYING":
                        bird.jump()
                        sounds["jump"].play()
                    elif game_state == "GAMEOVER":
                        # Oyunu sıfırla ve başlat
                        game_state = "START"
                        score = 0
                        high_score = persistence.load_high_score()
                        bird = Bird(bird_frames)
                        pipes_group.empty()
                        bob_timer = 0.0
                        high_score_saved = False
                        
                elif event.key == pygame.K_ESCAPE:
                    running = False
                    
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1: # Sol tık
                    if game_state == "START":
                        game_state = "PLAYING"
                        bird.jump()
                        sounds["jump"].play()
                    elif game_state == "PLAYING":
                        bird.jump()
                        sounds["jump"].play()
                    elif game_state == "GAMEOVER":
                        # Oyunu sıfırla ve başlat
                        game_state = "START"
                        score = 0
                        high_score = persistence.load_high_score()
                        bird = Bird(bird_frames)
                        pipes_group.empty()
                        bob_timer = 0.0
                        high_score_saved = False
            
            # Boru Üretme Olayı
            if event.type == SPAWNPIPE_EVENT and game_state == "PLAYING":
                # Ekranın hemen sağından (SCREEN_WIDTH + 10) yeni boru çiftini doğur
                top_p, bottom_p = spawn_pipe_pair(SCREEN_WIDTH + 10)
                pipes_group.add(top_p, bottom_p)

        # 6. Oyun Durumuna Göre Mantıksal Güncellemeler
        if game_state == "START":
            # Havada asılı kalma (bobbing) efekti
            bob_timer += 0.08
            bird.y = BIRD_START_Y + math.sin(bob_timer) * 6
            bird.rect.y = int(bird.y)
            bird.update(game_state)
            ground.update(game_state)
            
        elif game_state == "PLAYING":
            bird.update(game_state)
            pipes_group.update(game_state)
            ground.update(game_state)
            
            # Skor Kontrolü (Kuş boruyu geçince skor artışı)
            for pipe in pipes_group:
                if pipe.is_top and not pipe.passed:
                    if bird.rect.centerx > pipe.rect.centerx:
                        pipe.passed = True
                        score += 1
                        sounds["score"].play()
                        
            # Çarpışma Kontrolü (Borular)
            # Maske (piksel bazlı) çarpışma kontrolü
            collided_pipes = pygame.sprite.spritecollide(
                bird, pipes_group, False, pygame.sprite.collide_mask
            )
            if collided_pipes:
                sounds["hit"].play()
                bird.is_alive = False
                game_state = "COLLIDED"
                
            # Çarpışma Kontrolü (Zemin)
            # Kuşun alt kısmı zemine çarparsa oyun biter
            if bird.rect.bottom >= SCREEN_HEIGHT - GROUND_HEIGHT:
                sounds["hit"].play()
                sounds["die"].play()
                bird.is_alive = False
                game_state = "GAMEOVER"
                
        elif game_state == "COLLIDED":
            # Kuş boruya çarptı fakat henüz yere düşmedi
            bird.update(game_state)
            # Borular ve zemin durur, sadece kuş aşağı kayar
            if bird.rect.bottom >= SCREEN_HEIGHT - GROUND_HEIGHT:
                sounds["die"].play()
                game_state = "GAMEOVER"
                
        elif game_state == "GAMEOVER":
            # En yüksek skoru kontrol et ve kaydet
            if score > high_score:
                high_score = score
                if not high_score_saved:
                    persistence.save_high_score(high_score)
                    high_score_saved = True

        # 7. Ekrana Çizim Yapma (Rendering)
        # Önce arka plan (Gökyüzü ve binalar)
        screen.blit(bg_surface, (0, 0))
        
        # Boruları çiz
        pipes_group.draw(screen)
        
        # Zemini çiz (boruların önünde kalmalı)
        ground.draw(screen)
        
        # Kuşu çiz (en ön katmanda)
        bird.draw(screen)
        
        # Arayüzü (UI) oyun durumuna göre çiz
        if game_state == "START":
            ui.draw_start_screen(screen)
        elif game_state == "PLAYING" or game_state == "COLLIDED":
            ui.draw_play_screen(screen, score)
        elif game_state == "GAMEOVER":
            ui.draw_game_over_screen(screen, score, high_score)
            
        # Ekranı güncelle
        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
