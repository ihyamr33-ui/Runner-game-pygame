"""Uji headless: jalankan game 600 frame dan buat 3 screenshot."""
import os

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

import pygame

from main import Game, Enemy, WIDTH, HEIGHT

BASE = os.path.dirname(os.path.abspath(__file__))
SHOTS = os.path.join(BASE, "screenshots")
os.makedirs(SHOTS, exist_ok=True)


class Keys(dict):
    def __getitem__(self, k):
        return self.get(k, False)


def shot(screen, name):
    path = os.path.join(SHOTS, name)
    pygame.image.save(screen, path)
    print(f"OK screenshot {name}: {os.path.getsize(path)//1024} KB, {WIDTH}x{HEIGHT}")


pygame.init()
try:
    pygame.mixer.init()
except pygame.error:
    pass
screen = pygame.display.set_mode((WIDTH, HEIGHT))
game = Game(screen)

game.draw()
shot(screen, "01-intro.png")

game.state = "playing"
for frame in range(600):
    keys = Keys()
    keys[pygame.K_SPACE] = True
    keys[pygame.K_RIGHT] = (frame // 60) % 2 == 0
    keys[pygame.K_LEFT] = not keys[pygame.K_RIGHT]
    game.update(keys)
    game.draw()
    if frame == 300:
        shot(screen, "02-gameplay.png")
print("OK 600 frame berjalan tanpa crash, skor:", game.score)

# Paksa game over untuk screenshot
game.lives = 1
e = Enemy()
e.rect.center = game.player.rect.center
game.enemies.add(e)
game.update(Keys())
assert game.state == "gameover", game.state
game.draw()
shot(screen, "03-gameover.png")
print("SEMUA UJI LULUS")
