---
name: carousel-gravel
description: Buat carousel Instagram buat akun gravel/sepeda @gravel_cindul dengan gaya KCIC (foto full-bleed, judul Luckiest Guy lime outline hitam, garis doodle lime nyambung antar slide, ikon doodle, sticker, footer @gravel_cindul + n/N). Pakai setiap kali user minta carousel soal sepeda, gowes, gravel, TOTO, atau akun @gravel_cindul. JANGAN dipakai buat konten running/trail @cindul47; itu pakai skill carousel-cindul.
---

# Carousel @gravel_cindul (gaya KCIC)

## Akun mana pakai gaya mana (jangan ketuker)
| Akun | Topik | Gaya |
|---|---|---|
| **@gravel_cindul** | sepeda, gravel, TOTO | **skill ini** (Luckiest Guy lime, doodle) |
| **@cindul47** | running, trail | skill **carousel-cindul** (Anton + Caveat Brush, paper cut-out, masking) |

Contoh jadi: `instagram/carousel-kcic/`, `instagram/carousel-habit-v3/`, `instagram/carousel-toto-padalarang/`.

## Ciri gaya
- 1080×1350, foto **full-bleed** + gradasi gelap atas-bawah + grain halus.
- Label kecil **lime `#C8F031`** Inter 800 letter-spaced (lokasi / km) di atas judul.
- Judul **Luckiest Guy** lime, outline hitam tebal + bayangan hitam offset. Baris kedua opsional putih.
- Deskripsi **putih Inter 800**, 1–2 baris pendek, gaya ngobrol.
- **Garis doodle lime** (outline hitam) bergelombang dekat bawah, **nyambung** dari slide pertama sampai terakhir.
- Ikon doodle lime outline hitam: bintang, petir, matahari senyum, bendera, pin, tetes hujan, kopi, kamera. Satu per slide, di pojok kosong.
- Footer: `@gravel_cindul` kiri bawah, `n/N` kanan bawah.
- Tambahan kalau perlu: foto tempel (frame putih + outline hitam, miring dikit), cut-out PNG (outline putih + hitam), sticker kotak Luckiest Guy (lime/putih/merah) buat harga atau fakta kecil.
- Cover: judul besar + `SWIPE →`. Penutup: latar blur gelap + pertanyaan CTA buat komen.
- Tanpa nomor/list di judul, tanpa gaya "tips" kaku.

## Alur kerja
1. Kumpulin foto/frame (dari foto user atau potongan video: `ffmpeg -ss <detik> -i clip.MOV -frames:v 1 x.png`). Bikin lembar kandidat berkode huruf.
2. **Storyboard dulu** (tabel: slide, label, judul, deskripsi, foto, tambahan). Kirim ke user, **tunggu oke** baru render.
3. Jangan ngarang angka, lokasi, harga, kejadian. Data jam: tampilkan **km saja**.
4. Cut-out objek: `rembg` (`pip install rembg onnxruntime`), cek visual hasilnya, crop sisa benda lain.
5. Build script per carousel:
   ```python
   import sys; sys.path.insert(0, '<skill>/scripts'); from gravel_lib import build
   S = [dict(bg='cover.jpg', tag='GRAVEL · BANDUNG BARAT', title='50 KM', size=250,
             title2='BARENG TOTO', desc='Padalarang – Bandung,<br>balik lagi.', swipe=True,
             icons=[('sun', 930, 560, .8)]), ...]
   build(S, 'carousel.html', fonts_dir='<skill>/fonts')
   ```
   Semua field ada di docstring `scripts/gravel_lib.py`.
6. Render: `node <skill>/scripts/render.js carousel.html <outdir> <jumlah_slide>` → `slide-1.png …` + `full.png`.
7. Cek preview `full.png` (teks gak ketutup, cut-out gak kepotong, garis nyambung), lalu kirim per slide + caption.

## Caption
Hook 1 kalimat, cerita 2–3 kalimat santai pakai data user, satu ajakan komen, 3–5 hashtag (#gowesbandung #gravelbandung #bandungbarat #sepedaan). Tanpa tanda pisah panjang, tanpa emoji berlebihan.
