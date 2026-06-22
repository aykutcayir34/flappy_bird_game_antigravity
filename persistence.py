# persistence.py
import os
from settings import HIGH_SCORE_FILE

def load_high_score() -> int:
    """En yüksek skoru highscore.txt dosyasından okur."""
    if not os.path.exists(HIGH_SCORE_FILE):
        return 0
    try:
        with open(HIGH_SCORE_FILE, "r") as f:
            content = f.read().strip()
            return int(content) if content.isdigit() else 0
    except (IOError, ValueError):
        return 0

def save_high_score(score: int):
    """Yeni en yüksek skoru highscore.txt dosyasına yazar."""
    try:
        with open(HIGH_SCORE_FILE, "w") as f:
            f.write(str(score))
    except IOError:
        pass  # Kayıt başarısız olursa oyunu bozma
