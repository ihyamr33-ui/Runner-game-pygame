"""Space Shooter — game tembak luar angkasa dengan Pygame.

Tombol panah: gerakkan pesawat. Spasi: menembak.
Musuh turun dari atas; tembak musuh untuk menambah skor.
Bertabrakan dengan musuh mengurangi nyawa.
"""
import os
import random
import sys

import pygame

BASE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(BASE, "assets")
WIDTH, HEIGHT = 800, 600


def load_image(name):
    return pygame.image.load(os.path.join(ASSETS, name)).convert_alpha()


class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = load_image("player.png")
        self.rect = self.image.get_rect(midbottom=(WIDTH // 2, HEIGHT - 30))
        self.speed = 6
        self.cooldown = 0

    def update(self, keys):
        if keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT]:
            self.rect.x += self.speed
        if keys[pygame.K_UP]:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN]:
            self.rect.y += self.speed
        self.rect.clamp_ip(pygame.Rect(0, 0, WIDTH, HEIGHT))
        if self.cooldown > 0:
            self.cooldown -= 1

    def shoot(self, bullets, sound):
        if self.cooldown == 0:
            bullets.add(Bullet(self.rect.centerx, self.rect.top))
            self.cooldown = 12
            if sound:
                sound.play()


class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = load_image("bullet.png")
        self.rect = self.image.get_rect(midbottom=(x, y))

    def update(self):
        self.rect.y -= 10
        if self.rect.bottom < 0:
            self.kill()


class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = load_image("enemy.png")
        self.rect = self.image.get_rect(midtop=(random.randint(40, WIDTH - 40), -50))
        self.speed = random.randint(2, 5)

    def update(self):
        self.rect.y += self.speed
        if self.rect.top > HEIGHT:
            self.kill()


class Game:
    def __init__(self, screen):
        self.screen = screen
        self.background = load_image("background.png")
        self.font = pygame.font.Font(None, 40)
        self.big_font = pygame.font.Font(None, 72)
        self.shoot_sound = self._sound("shoot.wav")
        self.boom_sound = self._sound("explosion.wav")
        self.state = "intro"
        self.reset()

    def _sound(self, name):
        try:
            return pygame.mixer.Sound(os.path.join(ASSETS, name))
        except pygame.error:
            return None

    def reset(self):
        self.player = Player()
        self.bullets = pygame.sprite.Group()
        self.enemies = pygame.sprite.Group()
        self.score = 0
        self.lives = 3
        self.spawn_timer = 0

    def update(self, keys):
        if self.state != "playing":
            return
        self.player.update(keys)
        if keys[pygame.K_SPACE]:
            self.player.shoot(self.bullets, self.shoot_sound)
        self.bullets.update()
        self.enemies.update()
        self.spawn_timer += 1
        if self.spawn_timer >= 45:
            self.enemies.add(Enemy())
            self.spawn_timer = 0
        hits = pygame.sprite.groupcollide(self.bullets, self.enemies, True, True)
        if hits:
            self.score += 10 * len(hits)
            if self.boom_sound:
                self.boom_sound.play()
        if pygame.sprite.spritecollide(self.player, self.enemies, True):
            self.lives -= 1
            if self.boom_sound:
                self.boom_sound.play()
            if self.lives <= 0:
                self.state = "gameover"

    def draw_text(self, text, font, y, color=(255, 255, 255)):
        surf = font.render(text, True, color)
        self.screen.blit(surf, surf.get_rect(center=(WIDTH // 2, y)))

    def draw(self):
        self.screen.blit(self.background, (0, 0))
        if self.state == "intro":
            self.draw_text("SPACE SHOOTER", self.big_font, 200, (120, 220, 255))
            self.draw_text("Panah: bergerak   Spasi: menembak", self.font, 290)
            self.draw_text("Tekan ENTER untuk mulai", self.font, 350, (255, 230, 120))
        elif self.state == "playing":
            self.enemies.draw(self.screen)
            self.bullets.draw(self.screen)
            self.screen.blit(self.player.image, self.player.rect)
            hud = self.font.render(f"Skor: {self.score}   Nyawa: {self.lives}", True, (255, 255, 255))
            self.screen.blit(hud, (16, 12))
        elif self.state == "gameover":
            self.draw_text("GAME OVER", self.big_font, 220, (255, 90, 90))
            self.draw_text(f"Skor akhir: {self.score}", self.font, 310)
            self.draw_text("Tekan ENTER untuk main lagi", self.font, 370, (255, 230, 120))


def main():
    pygame.init()
    try:
        pygame.mixer.init()
        pygame.mixer.music.load(os.path.join(ASSETS, "music.wav"))
        pygame.mixer.music.set_volume(0.4)
        pygame.mixer.music.play(-1)
    except pygame.error:
        pass
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Space Shooter")
    clock = pygame.time.Clock()
    game = Game(screen)
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                if game.state in ("intro", "gameover"):
                    game.reset()
                    game.state = "playing"
        game.update(pygame.key.get_pressed())
        game.draw()
        pygame.display.update()
        clock.tick(60)


if __name__ == "__main__":
    main()
