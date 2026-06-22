# ui_manager.py
# pyrefly: ignore [missing-import]
import pygame
from settings import SCREEN_WIDTH, SCREEN_HEIGHT, GROUND_HEIGHT, WHITE, BLACK, GOLD, BRONZE
from assets_generator import generate_medal_surface

class UIManager:
    def __init__(self):
        # Yazı tiplerini yükle (Sistemde Arial yoksa varsayılan Pygame fontuna döner)
        try:
            self.font_logo = pygame.font.SysFont("arial", 44, bold=True)
            self.font_title = pygame.font.SysFont("arial", 36, bold=True)
            self.font_score = pygame.font.SysFont("arial", 40, bold=True)
            self.font_ui = pygame.font.SysFont("arial", 20, bold=True)
            self.font_sub = pygame.font.SysFont("arial", 14, bold=True)
        except Exception:
            self.font_logo = pygame.font.Font(None, 54)
            self.font_title = pygame.font.Font(None, 44)
            self.font_score = pygame.font.Font(None, 48)
            self.font_ui = pygame.font.Font(None, 24)
            self.font_sub = pygame.font.Font(None, 16)

        # Madalya yüzeylerini önceden üret
        self.medals = {
            "bronze": generate_medal_surface("bronze"),
            "silver": generate_medal_surface("silver"),
            "gold": generate_medal_surface("gold"),
            "platinum": generate_medal_surface("platinum")
        }

    def render_text_with_outline(self, text, font, text_color, outline_color, outline_width=3):
        """Metni kalın siyah kenarlıkla render ederek retro arcade görünümü sağlar."""
        text_surf = font.render(text, True, text_color)
        w, h = text_surf.get_size()
        
        # Kenarlık için daha geniş bir yüzey oluştur
        surf = pygame.Surface((w + 2 * outline_width, h + 2 * outline_width), pygame.SRCALPHA)
        
        # Kenarlığı 8 yönde kaydırarak çiz
        for dx in (-outline_width, 0, outline_width):
            for dy in (-outline_width, 0, outline_width):
                if dx == 0 and dy == 0:
                    continue
                outline_surf = font.render(text, True, outline_color)
                surf.blit(outline_surf, (dx + outline_width, dy + outline_width))
                
        # Asıl metni merkeze yerleştir
        surf.blit(text_surf, (outline_width, outline_width))
        return surf

    def draw_start_screen(self, screen):
        """Başlangıç (Ana Menü) ekranını çizer."""
        # 1. Başlık "FLAPPY BIRD"
        logo_surf = self.render_text_with_outline("FLAPPY BIRD", self.font_logo, (247, 182, 0), BLACK, 4)
        logo_rect = logo_surf.get_rect(center=(SCREEN_WIDTH // 2, 130))
        screen.blit(logo_surf, logo_rect)

        # 2. "HAZIR OL" yazısı
        ready_surf = self.render_text_with_outline("HAZIR OL!", self.font_title, WHITE, BLACK, 3)
        ready_rect = ready_surf.get_rect(center=(SCREEN_WIDTH // 2, 230))
        screen.blit(ready_surf, ready_rect)

        # 3. Zıplama / Başlama Talimatı
        inst_surf = self.render_text_with_outline("BAŞLAMAK İÇİN SPACE'E BASIN", self.font_ui, WHITE, BLACK, 2)
        inst_rect = inst_surf.get_rect(center=(SCREEN_WIDTH // 2, 340))
        screen.blit(inst_surf, inst_rect)
        
        # 4. Alternatif Fare Talimatı
        mouse_surf = self.render_text_with_outline("veya Tıklayın", self.font_sub, WHITE, BLACK, 2)
        mouse_rect = mouse_surf.get_rect(center=(SCREEN_WIDTH // 2, 375))
        screen.blit(mouse_surf, mouse_rect)

    def draw_play_screen(self, screen, score):
        """Oyun içi anlık skor göstergesini çizer."""
        score_surf = self.render_text_with_outline(str(score), self.font_score, WHITE, BLACK, 3)
        score_rect = score_surf.get_rect(center=(SCREEN_WIDTH // 2, 50))
        screen.blit(score_surf, score_rect)

    def draw_game_over_screen(self, screen, score, high_score):
        """Oyun bitti ekranını, skorbordu ve kazanılan madalyayı çizer."""
        # 1. "OYUN BİTTİ" Başlığı
        go_surf = self.render_text_with_outline("OYUN BİTTİ", self.font_logo, (247, 91, 0), BLACK, 4)
        go_rect = go_surf.get_rect(center=(SCREEN_WIDTH // 2, 130))
        screen.blit(go_surf, go_rect)

        # 2. Skorbord Paneli (Bej rengi retro kutu)
        panel_width, panel_height = 280, 150
        panel_x = (SCREEN_WIDTH - panel_width) // 2
        panel_y = 190
        
        # Panel Gövdesi
        panel_surf = pygame.Surface((panel_width, panel_height), pygame.SRCALPHA)
        # Kenarlık
        pygame.draw.rect(panel_surf, BLACK, (0, 0, panel_width, panel_height), 0, 8)
        # İç Alan (Soft toprak bej rengi)
        pygame.draw.rect(panel_surf, (222, 216, 149), (4, 4, panel_width - 8, panel_height - 8), 0, 6)
        screen.blit(panel_surf, (panel_x, panel_y))

        # 3. Skorbord İç Metinleri (Skor & En Yüksek Skor)
        lbl_score = self.font_ui.render("SKOR", True, (80, 80, 80))
        lbl_best = self.font_ui.render("EN YÜKSEK", True, (80, 80, 80))
        
        screen.blit(lbl_score, (panel_x + 130, panel_y + 20))
        screen.blit(lbl_best, (panel_x + 130, panel_y + 80))

        # Değerler (Büyük retro sayılar)
        val_score = self.render_text_with_outline(str(score), self.font_score, WHITE, BLACK, 2)
        val_best = self.render_text_with_outline(str(high_score), self.font_score, WHITE, BLACK, 2)
        
        # Değerleri sağa yasla
        val_score_rect = val_score.get_rect(right=panel_x + panel_width - 25, centery=panel_y + 35)
        val_best_rect = val_best.get_rect(right=panel_x + panel_width - 25, centery=panel_y + 95)
        
        screen.blit(val_score, val_score_rect)
        screen.blit(val_best, val_best_rect)

        # 4. Madalya Kazanımı
        medal_type = None
        if score >= 40:
            medal_type = "platinum"
        elif score >= 30:
            medal_type = "gold"
        elif score >= 20:
            medal_type = "silver"
        elif score >= 10:
            medal_type = "bronze"

        # Madalya Kutusu Çizimi (Skorbordun solunda)
        medal_box_x = panel_x + 30
        medal_box_y = panel_y + 45
        
        # Madalya yuvası kenarlığı
        pygame.draw.circle(screen, BLACK, (medal_box_x + 22, medal_box_y + 22), 24, 2)
        pygame.draw.circle(screen, (180, 170, 110), (medal_box_x + 22, medal_box_y + 22), 22)

        # Madalyayı çiz (Eğer kazanıldıysa)
        if medal_type:
            screen.blit(self.medals[medal_type], (medal_box_x, medal_box_y))

        # 5. Yeni Rekor "NEW" Etiketi
        if score > 0 and score >= high_score:
            new_tag = self.render_text_with_outline("YENİ", self.font_sub, GOLD, BLACK, 2)
            # En yüksek skorun hemen yanına yerleştir
            screen.blit(new_tag, (panel_x + 130, panel_y + 110))

        # 6. Tekrar Oyna Talimatı (Yanıp sönme efekti eklenebilir, şimdilik sabit)
        restart_surf = self.render_text_with_outline("SPACE'E BASARAK YENİDEN BAŞLATIN", self.font_ui, WHITE, BLACK, 2)
        restart_rect = restart_surf.get_rect(center=(SCREEN_WIDTH // 2, 400))
        screen.blit(restart_surf, restart_rect)
