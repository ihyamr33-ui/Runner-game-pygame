"""Membuat aset gambar dan suara space shooter murni dari kode."""
import math
import os
import random
import struct
import wave

import pygame

BASE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(BASE, "assets")
os.makedirs(ASSETS, exist_ok=True)


def save(surf, name):
    pygame.image.save(surf, os.path.join(ASSETS, name))
    print("OK", name)


def make_player():
    s = pygame.Surface((56, 56), pygame.SRCALPHA)
    pygame.draw.polygon(s, (80, 200, 255), [(28, 2), (52, 48), (38, 40), (18, 40), (4, 48)])
    pygame.draw.polygon(s, (20, 90, 180), [(28, 2), (38, 40), (18, 40)])
    pygame.draw.circle(s, (255, 255, 255), (28, 24), 7)
    pygame.draw.circle(s, (255, 170, 40), (28, 24), 4)
    pygame.draw.polygon(s, (255, 120, 40), [(22, 44), (34, 44), (28, 56)])
    return s


def make_enemy():
    s = pygame.Surface((50, 44), pygame.SRCALPHA)
    pygame.draw.ellipse(s, (220, 60, 80), (2, 10, 46, 26))
    pygame.draw.ellipse(s, (255, 120, 140), (13, 2, 24, 18))
    for x in (12, 25, 38):
        pygame.draw.circle(s, (255, 230, 80), (x, 26), 4)
    return s


def make_bullet():
    s = pygame.Surface((8, 20), pygame.SRCALPHA)
    pygame.draw.ellipse(s, (255, 240, 120), (0, 0, 8, 20))
    pygame.draw.ellipse(s, (255, 255, 255), (2, 2, 4, 10))
    return s


def make_background():
    s = pygame.Surface((800, 600))
    for y in range(600):
        c = (5 + y // 40, 8 + y // 60, 35 + y // 25)
        pygame.draw.line(s, c, (0, y), (800, y))
    rng = random.Random(42)
    for _ in range(180):
        x, y = rng.randrange(800), rng.randrange(600)
        r = rng.choice([1, 1, 2])
        pygame.draw.circle(s, (255, 255, 255), (x, y), r)
    return s


def write_wav(name, samples, rate=22050):
    path = os.path.join(ASSETS, name)
    with wave.open(path, "w") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        frames = b"".join(struct.pack("<h", int(max(-1, min(1, x)) * 30000)) for x in samples)
        w.writeframes(frames)
    print("OK", name)


def make_sounds():
    rate = 22050
    # Tembakan: nada turun cepat
    shot = [math.sin(2 * math.pi * (900 - 600 * i / (rate * 0.15)) * i / rate) * (1 - i / (rate * 0.15))
            for i in range(int(rate * 0.15))]
    write_wav("shoot.wav", shot, rate)
    # Ledakan: noise menurun
    rng = random.Random(7)
    boom = [rng.uniform(-1, 1) * (1 - i / (rate * 0.4)) ** 2 for i in range(int(rate * 0.4))]
    write_wav("explosion.wav", boom, rate)
    # Musik latar chiptune sederhana, loop 4 detik
    notes = [262, 330, 392, 523, 392, 330, 294, 349, 440, 587, 440, 349, 262, 330, 392, 523]
    music = []
    per = rate // 4
    for f in notes:
        for i in range(per):
            env = 1 - 0.5 * i / per
            music.append(0.35 * env * math.sin(2 * math.pi * f * i / rate)
                         + 0.15 * env * math.sin(2 * math.pi * f / 2 * i / rate))
    write_wav("music.wav", music, rate)


if __name__ == "__main__":
    pygame.init()
    pygame.display.set_mode((1, 1))
    save(make_player(), "player.png")
    save(make_enemy(), "enemy.png")
    save(make_bullet(), "bullet.png")
    save(make_background(), "background.png")
    make_sounds()
    print("SEMUA ASET SELESAI")
