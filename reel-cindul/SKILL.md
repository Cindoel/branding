---
name: reel-cindul
description: Edit video vertikal Reels/TikTok gaya Cindul (Style C sporty) dari raw footage user — gravel @gravel_cindul, lari @cindul47, Journey of Pengangguran @papahkahfi, konten islami (Men of Fajr). Pakai saat user kirim link/footage dan minta "edit", "kasih hook", "kasih caption/tape", "pake GPX", atau "bikin kayak yang kemarin".
---

# Reel style Cindul — panduan editing

Semua video **1080×1920, 30 fps**. Overlay digambar pakai PIL (`scripts/reel_lib.py`), dirakit `scripts/render_reel.py`,
audio di-mix `scripts/audio_mix.py`. Bahasa ngobrol ke user: Indonesia santai ("bro"), singkat.

## 1. Aturan wajib (dari koreksi user, jangan dilanggar)
- **Jangan pernah speed-up footage.** Jangan ubah urutan susunan user. Video gabungan dari user = utuh, kita cuma kasih overlay.
- **Audio asli tanpa filter** — cuma gain + limiter. Target **kenceng ~-10 s/d -11 LUFS**, peak ≤ -0.8 dBFS,
  level antar segmen rata ("jangan jomplang" → `level_audio.py`).
- **Musik**: TIDAK boleh bikinan AI. Pakai lagu kiriman user sebagai backsound + ducking tiap ngomong;
  kalau gak ada, rekomendasiin lagu viral buat dia tambahin sendiri di app.
- **Selalu ada end card + CTA.**
- **Jangan nutup muka / objek penting.** Teks atas di area 300–650 dengan scrim, tape di bawah (~y 1390), caption ~y 1190.
- **Kartu: posisi dikunci, gak numpuk, ~3 detik** masing-masing. Satu-satu: muncul → hilang ("satu satu aja"), bukan list numpuk.
- **Masking/segmentasi cuma di shot statis.**
- **Kirim board dulu**, render setelah user bilang "render" / "oke". Revisi kecil boleh langsung render.
- Abis render: kasih **caption posting** — singkat, emoji dikit, gak kayak bot.
- **Cover = frame pertama.**
- **Fact-check.** Jangan ngarang angka/lokasi/kejadian. Nama brand ditulis benar: **G-Shock**, **GBD-200**.
  Kata/nama yang gak kedengeran jelas di audio → tanya user, jangan nebak.
- Gak suka font script yang "AI banget". Untuk islami pakai **Aref Ruqaa**; quote/cerita pakai **Caveat Brush** (handwriting).
- **Privasi:** GPX start/finish (rumah) disamarkan **600 m**. **Jangan commit GPX mentah, data kesehatan, atau lokasi** ke repo.
  Email/data pribadi user jangan dikirim ke layanan luar.

## 2. Palet & font
| nama | hex | dipakai buat |
|---|---|---|
| INK | `#0E0E0E` | kotak caption 88%, end card (pakai grain), teks di tape volt/cream |
| CREAM | `#F3EDE1` | teks utama, kartu follow/stat |
| VOLT | `#D6FF3A` | baris judul hook, kata besar, rute aktif, handle CTA |
| RED | `#E8344E` | tape momen apes/sakit/ujan |
| GREY | `#968E8A` | label kecil di kartu |

Font (`fonts/`, semua OFL): **Anton** (judul, kata besar, tape), **Inter SemiBold/Bold** (caption, label micro letter-spaced),
**Caveat Brush** (quote end card), **Aref Ruqaa** (latin + arab, konten islami), Caveat / Great Vibes (cadangan, hemat-hemat).

## 3. Layout (safe area)
- Safe: y **300–1530**; kolom teks x **84–948** (tengah kolom **CX = 516**, bukan 540 — kanan buat tombol like).
- Teks atas: pita rute y 330, kata besar y 320, kartu y 360–380, judul hook y 300.
- Caption y 1190 (naik ke 1250 kalau ada tape), tape y 1390.

## 4. Komponen (lihat `examples/00_contact_sheet.jpg`)
1. **Hook ~3 dtk** (`hook_cover`): 1–2 potongan momen terkuat dari video (mis. "pantat gue sakit" + "Cimindi banjir").
   Label micro tengah ("GRAVEL RIDE · 50 KM"), baris 1 Anton **VOLT** besar, baris 2 Anton **cream**. Klip ke-2 teks slam/pop.
   Lalu **flash putih** 0,12 dtk masuk ke video utama. Gaya acuan: **Tebing 125**.
2. **Cover stack** (`cover_stack`) alternatif: 3 baris Anton rata kiri, baris terakhir volt, foto diredupin 62% (Kolong Kereta Cepat / Racun Sepeda).
3. **Caption karaoke** (`caption_at`): kotak INK + Inter SemiBold 42, kata yang belum diucap redup. Diambil dari transkrip,
   dirapikan (bahasa gaul tetap, Sunda tetap: "nyeri bujur").
4. **Tape momen** (`tape`): blok warna + Anton, miring ±2–3°, pop masuk. Volt = seru/info, Red = apes/sakit/ujan, Cream = netral.
5. **Kata besar** (`giant`): Anton volt 300, bayangan lembut, tanpa outline (KM 23, 50 KM!, BANJIR!, PULANG!).
6. **Pita rute** (`ribbon`): START → titik-titik → PULANG, progres volt, titik yang lewat dicentang, titik aktif volt+besar.
   Muncul tiap sampai checkpoint, ~2–3 dtk.
7. **Kartu follow** (`follow_card`): cream, handle Anton, tombol Follow → Following (animasi tap). Taruh di shot tanpa muka, tengah video.
8. **Kartu data** (`stat_card`): data jam (km/waktu/bpm) atau harga makanan. Lurus, gak miring.
9. **Slide GPX** (`GpxSlide`): peta rute digambar bertahap, privacy zone 600 m, 6 kotak statistik, profil ketinggian.
   **Cek glitch barometer** (ketinggian loncat gak masuk akal → matiin profil & tanjakan, `show_elevation: false`).
10. **End card**: sporty (`end_card`: "SAMPAI KILOMETER / BERIKUTNYA." + handle volt) atau cerita (`end_card_quote`, Caveat Brush).
    Opsi: background blur hitam kalau user gak pede mukanya keliatan.
11. **Efek**: `SlowShutter` (motion blur buat footage lari, cut-aware), `typewriter` + `sfx_typewriter.py` (jam muncul diketik + bunyi mesin tik).

## 5. CTA per akun
- Gravel/sepeda (Toto): **@GRAVEL_CINDUL** — TikTok + Instagram.
- Lari / Men of Fajr / branding: **@CINDUL47**.
- Journey of Pengangguran: IG **@papahkahfi**.

## 6. Alur kerja
1. Download dari Drive: `https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t`.
2. Re-encode: `ffmpeg -i src.mp4 -r 30 -vf scale=1080:1920,format=yuv420p -an -c:v libx264 -crf 14 base.mp4`.
3. Kenali isi: contact sheet per detik, scene cut (`select='gt(scene,0.25)',showinfo`), transkrip faster-whisper `small`
   (`word_timestamps=True`, `vad_filter=True`, `language='id'`; kalau ada bahasa Sunda coba `language='su'` di potongan itu).
4. Isi `config.json` (template: `config_contoh.json`). GPX: `scripts/gpx_parse.py`.
5. `render_reel.py config.json board` → kirim board, tunggu "render". Sebut hal yang ditebak (nama orang/jalan) biar dikoreksi.
6. `render_reel.py config.json render` → `audio_mix.py` → mux → kirim video + caption posting.

Lihat `README.md` buat perintah lengkap.
