# Flappy Bird Pygame Clone 🐦🎮

Turkish description below / Türkçe açıklama aşağıdadır.

---

A faithful, fully playable recreation of the classic retro arcade game **Flappy Bird** built from scratch using Python and **Pygame**. 

To ensure complete portability and eliminate external resource dependency, **all assets (graphics, animations, and sound effects) are procedurally generated in code** using Pygame drawing functions and `numpy` math formulas.

## 🌟 Features

*   **Pixel-Perfect Collisions:** Uses Pygame mask-based collision checking for authentic retro gameplay difficulty.
*   **Procedural Retro Audio:** Authentic 8-bit sound effects (Jump, Score, Hit, Crash) synthesized mathematically in Python via `numpy`.
*   **Dynamic Visuals:** Procedurally drawn elements with green pipeline gradients, glowing skyline windows, scrolling background, and looping ground layer.
*   **Natural Flight Physics:** Bird tilts upwards on jump (wing flap) and gracefully nose-dives downward as gravity pulls it down.
*   **3-Frame Animation:** The bird features wing-flapping loops (Up, Flat, Down) which stop when the bird collides.
*   **Interactive UI & Medal System:** Custom outline arcade font rendering, high score tracking, and medal reward board (Bronze, Silver, Gold, Platinum) based on performance.
*   **Fault-Tolerant Audio:** Automatically falls back to silent execution (`DummySound`) if no audio hardware/driver is available on the machine.

---

## 🇹🇷 Özellikler

*   **Piksel Hassasiyetinde Çarpışmalar:** Doğru ve adil retro oyun zorluğu için Pygame maske tabanlı çarpışma kontrolü.
*   **Prosedürel Retro Sesler:** Zıplama, puan, boruya çarpma ve düşüş anlarındaki 8-bit ses efektleri `numpy` formülleriyle matematiksel olarak sentezlenir.
*   **Dinamik Görseller:** Renk geçişli yeşil borular, pencereleri ışıldayan şehir silüeti ve borularla eşzamanlı kayan zemin çizgisi.
*   **Doğal Uçuş Fiziği:** Kuş zıplarken yukarı yönelir, yerçekiminin etkisiyle süzülürken burun üstü yere çakılır.
*   **3-Kare Kanat Animasyonu:** Kanat çırpma animasyonu (Yukarı, Düz, Aşağı kanat pozisyonları).
*   **Gelişmiş Arayüz ve Madalya Sistemi:** Kalın kenarlıklı retro arcade yazı tasarımları, en yüksek skor kaydı ve kazanılan puana göre madalyalar (Bronz, Gümüş, Altın, Platin).
*   **Güvenli Ses Yönetimi:** Ses aygıtı bulunmayan makinelerde çökmeyi önleyen otomatik sessiz mod (`DummySound`) koruması.

---

## 📸 Screenshots / Ekran Görüntüleri

<p align="center">
  <img src="assets/screenshot_start.png" width="31%" alt="Start Screen" />
  <img src="assets/screenshot_play.png" width="31%" alt="Gameplay" />
  <img src="assets/screenshot_gameover.png" width="31%" alt="Game Over" />
</p>

---

## 🕹️ Controls / Kontroller

| Action / Eylem | Key / Tuş |
| :--- | :--- |
| **Jump / Zıplama** | `SPACE` (Spacebar) or **Left Mouse Click** |
| **Start Game / Oyunu Başlatma** | `SPACE` or **Left Mouse Click** |
| **Restart / Yeniden Başlatma** | `SPACE` or **Left Mouse Click** |
| **Exit / Çıkış** | `ESC` (Escape) |

---

## 📂 Project Structure / Proje Yapısı

*   `main.py`: Entry point of the game, controls the game loop, events, and states (START, PLAYING, COLLIDED, GAMEOVER).
*   `settings.py`: Game constants, velocity caps, dimensions, and color configurations.
*   `bird.py`: The Bird sprite class handling physics, rotation, and animation state.
*   `pipe.py`: Pipe pair spawning logic, movement, and collision masks.
*   `scroller.py`: Loop handling for the ground strip scrolling logic.
*   `ui_manager.py`: Text renderer, outline generator, game overlays, and medal scoreboard drawing.
*   `assets_generator.py`: Generates all bitmap graphics and synthesizes sound wave data from scratch.
*   `persistence.py`: Saves/Loads high score from local `highscore.txt`.

---

## ⚙️ Installation & Setup / Kurulum ve Çalıştırma

### Prerequisites / Gereksinimler
Make sure you have **Python 3.8+** installed.

### Setup Steps / Kurulum Adımları

1.  **Clone the repository / Repoyu klonlayın:**
    ```bash
    git clone https://github.com/aykutcayir34/flappy_bird_game_antigravity.git
    cd flappy_bird_game_antigravity
    ```

2.  **Create and activate a virtual environment (Optional) / Sanal ortam oluşturup aktif edin (İsteğe bağlı):**
    ```bash
    python3 -m venv venv
    source venv/bin/activate  # On macOS/Linux
    # venv\Scripts\activate   # On Windows
    ```

3.  **Install dependencies / Bağımlılıkları kurun:**
    ```bash
    pip install pygame numpy
    ```

4.  **Run the game / Oyunu çalıştırın:**
    ```bash
    python3 main.py
    ```
