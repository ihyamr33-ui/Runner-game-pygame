"""Runner Game - Tugas 1 Pemrograman Game (Python + Pygame).

Langkah 5: skor berdasarkan waktu bertahan, animasi jalan pemain,
dan suara lompat. Ini versi lengkap game-nya.

Cara main: tekan SPASI untuk melompat menghindari siput di tanah.
Jangan melompat saat ada lalat di udara. Bertahan selama mungkin!
"""

import os
import random

import pygame
from sys import exit

BASE = os.path.dirname(os.path.abspath(__file__))
FLOOR_Y = 300
SPAWN_EVENT = pygame.USEREVENT + 1


class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((800, 400))
        pygame.display.set_caption("Runner Game")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 50)
        self.font_small = pygame.font.Font(None, 32)

        # Memuat semua gambar
        self.sky = pygame.image.load(os.path.join(BASE, "assets", "sky.png")).convert()
        self.ground = pygame.image.load(os.path.join(BASE, "assets", "ground.png")).convert()
        self.player_walk = [
            pygame.image.load(os.path.join(BASE, "assets", "player_walk1.png")).convert_alpha(),
            pygame.image.load(os.path.join(BASE, "assets", "player_walk2.png")).convert_alpha(),
        ]
        self.player_jump_img = pygame.image.load(
            os.path.join(BASE, "assets", "player_jump.png")
        ).convert_alpha()
        self.snail_img = pygame.image.load(
            os.path.join(BASE, "assets", "snail.png")
        ).convert_alpha()
        self.fly_img = pygame.image.load(
            os.path.join(BASE, "assets", "fly.png")
        ).convert_alpha()

        # Suara lompat (dibuat oleh make_assets.py)
        try:
            pygame.mixer.init()
            self.jump_sound = pygame.mixer.Sound(os.path.join(BASE, "assets", "jump.wav"))
        except pygame.error:
            self.jump_sound = None

        self.anim_index = 0
        self.anim_timer = 0
        self.reset()
        self.state = "intro"  # intro | playing | gameover
        self.score = 0
        self.start_time = 0

    def reset(self):
        """Mengembalikan posisi pemain dan mengosongkan musuh."""
        self.player_rect = self.player_walk[0].get_rect(midbottom=(80, FLOOR_Y))
        self.player_gravity = 0
        self.enemies = []  # daftar dict: {"rect": Rect, "img": Surface, "speed": int}

    def start_game(self):
        self.reset()
        self.start_time = pygame.time.get_ticks()
        self.score = 0
        self.state = "playing"

    def spawn_enemy(self):
        """Menambah satu musuh secara acak: siput (tanah) atau lalat (udara)."""
        if random.choice(["snail", "fly"]) == "snail":
            rect = self.snail_img.get_rect(midbottom=(random.randint(900, 1100), FLOOR_Y))
            self.enemies.append({"rect": rect, "img": self.snail_img, "speed": 5})
        else:
            rect = self.fly_img.get_rect(midbottom=(random.randint(900, 1100), 190))
            self.enemies.append({"rect": rect, "img": self.fly_img, "speed": 6})

    def jump(self):
        if self.player_rect.bottom >= FLOOR_Y:
            self.player_gravity = -20
            if self.jump_sound:
                self.jump_sound.play()

    def handle_event(self, event):
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        if event.type == SPAWN_EVENT and self.state == "playing":
            self.spawn_enemy()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if self.state == "intro":
                self.start_game()
            elif self.state == "playing":
                self.jump()
            elif self.state == "gameover":
                self.start_game()

    def player_image(self):
        """Memilih gambar pemain: frame lompat di udara, animasi jalan di tanah."""
        if self.player_rect.bottom < FLOOR_Y:
            return self.player_jump_img
        self.anim_timer += 1
        if self.anim_timer >= 12:  # ganti frame tiap 12 frame (~0,2 detik)
            self.anim_timer = 0
            self.anim_index = 1 - self.anim_index
        return self.player_walk[self.anim_index]

    def update(self):
        if self.state != "playing":
            return
        # Skor = detik bertahan sejak permainan dimulai
        self.score = (pygame.time.get_ticks() - self.start_time) // 1000
        # Gravitasi pemain
        self.player_gravity += 1
        self.player_rect.y += self.player_gravity
        if self.player_rect.bottom >= FLOOR_Y:
            self.player_rect.bottom = FLOOR_Y
            self.player_gravity = 0
        # Gerakkan musuh ke kiri, hapus yang sudah keluar layar
        for enemy in self.enemies:
            enemy["rect"].x -= enemy["speed"]
        self.enemies = [e for e in self.enemies if e["rect"].right > 0]
        # Tabrakan pemain dengan musuh -> game over
        for enemy in self.enemies:
            if self.player_rect.colliderect(enemy["rect"]):
                self.state = "gameover"

    def draw_text(self, text, font, center, color=(30, 30, 30)):
        surf = font.render(text, True, color)
        self.screen.blit(surf, surf.get_rect(center=center))

    def draw(self):
        self.screen.blit(self.sky, (0, 0))
        self.screen.blit(self.ground, (0, 300))
        if self.state == "intro":
            self.draw_text("RUNNER GAME", self.font, (400, 110))
            self.draw_text("Tekan SPASI untuk mulai", self.font_small, (400, 160))
            self.screen.blit(self.player_walk[0], self.player_rect)
        elif self.state == "playing":
            for enemy in self.enemies:
                self.screen.blit(enemy["img"], enemy["rect"])
            self.screen.blit(self.player_image(), self.player_rect)
            self.draw_text(f"Skor: {self.score}", self.font_small, (400, 30))
        elif self.state == "gameover":
            for enemy in self.enemies:
                self.screen.blit(enemy["img"], enemy["rect"])
            self.screen.blit(self.player_walk[0], self.player_rect)
            self.draw_text("GAME OVER", self.font, (400, 110), (200, 30, 30))
            self.draw_text(f"Skor kamu: {self.score}", self.font_small, (400, 160))
            self.draw_text("Tekan SPASI untuk main lagi", self.font_small, (400, 195))
        pygame.display.update()

    def run(self):
        pygame.time.set_timer(SPAWN_EVENT, 1500)  # musuh muncul tiap 1,5 detik
        while True:
            for event in pygame.event.get():
                self.handle_event(event)
            self.update()
            self.draw()
            self.clock.tick(60)


if __name__ == "__main__":
    Game().run()
