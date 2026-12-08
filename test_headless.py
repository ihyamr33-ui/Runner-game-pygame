"""Uji otomatis tanpa layar (headless) untuk Runner Game.

Menjalankan game dengan driver dummy, mengambil screenshot 3 keadaan
(intro, gameplay, game over), dan memastikan tidak ada crash.

Jalankan:
    SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy python test_headless.py
"""

import os

import pygame

import main

SHOT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "screenshots")
os.makedirs(SHOT_DIR, exist_ok=True)


def shot(game, name):
    path = os.path.join(SHOT_DIR, name)
    pygame.image.save(game.screen, path)
    size = os.path.getsize(path)
    img = pygame.image.load(path)
    assert img.get_size() == (800, 400), f"ukuran salah: {img.get_size()}"
    assert size > 5000, f"file terlalu kecil: {size} byte"
    print(f"OK screenshot {name}: {size // 1024} KB, 800x400")
    return path


def main_test():
    game = main.Game()

    # 1) Layar intro
    game.draw()
    shot(game, "01-intro.png")

    # 2) Gameplay: mulai, tampilkan siput + lalat, skor dibuat 7 detik
    game.start_game()
    game.start_time = pygame.time.get_ticks() - 7000
    snail = game.snail_img.get_rect(midbottom=(520, main.FLOOR_Y))
    fly = game.fly_img.get_rect(midbottom=(680, 190))
    game.enemies = [
        {"rect": snail, "img": game.snail_img, "speed": 5},
        {"rect": fly, "img": game.fly_img, "speed": 6},
    ]
    for _ in range(30):
        game.update()
        game.draw()
    assert game.state == "playing", f"state tidak terduga: {game.state}"
    shot(game, "02-gameplay.png")

    # 3) Uji ketahanan: 600 frame dengan lompat dan spawn berkala
    for frame in range(600):
        if frame % 90 == 0:
            game.spawn_enemy()
        if frame % 50 == 0:
            game.jump()
        game.update()
        game.draw()
        if game.state == "gameover":
            game.start_game()
    print("OK 600 frame berjalan tanpa crash")

    # 4) Game over: tabrakkan siput ke pemain
    game.start_game()
    game.start_time = pygame.time.get_ticks() - 12000  # seolah bertahan 12 detik
    hit = game.snail_img.get_rect(midbottom=(game.player_rect.centerx, main.FLOOR_Y))
    game.enemies = [{"rect": hit, "img": game.snail_img, "speed": 5}]
    game.update()
    assert game.state == "gameover", f"seharusnya gameover, dapat: {game.state}"
    game.draw()
    shot(game, "03-gameover.png")

    print("SEMUA UJI LULUS")


if __name__ == "__main__":
    main_test()
