# Runner Game (Python + Pygame)

Game lari tanpa akhir (endless runner) yang dibuat untuk Tugas 1 mata
kuliah Pemrograman Game, mengikuti video Clear Code
"The ultimate introduction to Pygame"
(https://youtu.be/AY9MnQ4x3zk).

Oleh: Ihya Miftahurrohman (NIM 301250017), Kelas 3B Teknik Informatika UNIBBA

## Cara menjalankan

1. Pastikan Python 3 sudah terpasang.
2. Install Pygame:

   ```
   pip install pygame
   ```

   atau:

   ```
   pip install -r requirements.txt
   ```

3. Hasilkan semua aset game (sekali saja setelah clone, atau setiap
   kali folder `assets/` belum ada):

   ```
   python make_assets.py
   ```

   Perintah ini membuat folder `assets/` berisi langit, tanah, siput,
   lalat, suara lompat, dan sprite pemain (kucing oranye).

4. Jalankan game:

   ```
   python main.py
   ```

## Cara bermain

- Tekan **SPASI** untuk mulai dan untuk melompat.
- Lompat menghindari **siput** di tanah.
- Jangan melompat saat ada **lalat** di udara.
- Skor bertambah sesuai lama kamu bertahan. Jika menabrak musuh,
  permainan berakhir; tekan SPASI untuk main lagi.

## Isi repo

- `main.py` — kode utama game.
- `make_assets.py` — skrip pembuat aset gambar (PIL) dan suara lompat.
- `assets/` — gambar langit, tanah, pemain, siput, lalat, dan `jump.wav`.
  Folder ini tidak tersimpan di repo; dibuat dengan `python make_assets.py`.
- `test_headless.py` — uji otomatis tanpa layar + pengambil screenshot.
- `screenshots/` — screenshot intro, gameplay, dan game over.

## Riwayat commit (tahapan pembuatan)

1. Jendela kosong, clock, dan game loop
2. Surface latar langit dan tanah + generator aset PIL
3. Pemain: input keyboard, lompat, gravitasi, lantai
4. Musuh, timer spawn, tabrakan, dan game state
5. Skor, animasi pemain, dan suara lompat
6. README, requirements, uji headless, dan screenshot

## Catatan tentang repo ini

Repo ini di-upload ke GitHub sebagai satu snapshot commit melalui
konektor GitHub (hanya file teks yang bisa di-push), lalu ditambah commit
dokumentasi (CHANGELOG, hasil uji, LICENSE) sehingga total 5 commit.
Riwayat 7 commit lokal (jendela kosong, latar, pemain, musuh, skor,
dokumentasi, ganti sprite kucing) tidak ikut terpindah; seluruh kode dan
aset tetap lengkap dan bisa dijalankan setelah `python make_assets.py`.
