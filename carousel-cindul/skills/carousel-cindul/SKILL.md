---
name: "carousel-cindul"
description: "Buat carousel Instagram untuk @cindul47 (lari/trail) dan @gravel_cindul (gravel ride) dari foto asli user: efek paper cut-out, masking teks di belakang orang, foto di dalam huruf, halftone, font brush, warna lime + charcoal, garis elevasi bersambung. Termasuk recap tahunan (Recap 2026). WAJIB tanya isi carousel ke user dulu sebelum mengerjakan apa pun."
---

# Carousel Cindul (paper cut-out + masking)

Gaya ini menggabungkan:
- **Dasar:** carousel "Jalur Gravel Bawah KCIC" dan cover Reels Cindul: foto asli yang digelapkan, judul condensed lime/putih, handle + nomor halaman, garis elevasi lime yang menyambung dari slide ke slide.
- **Referensi running club:** font brush tulisan tangan, foto motion blur + grain, siluet halftone, pil ✳, label kotak, CTA oval, baris info kecil di atas.
- **Referensi kolase (poster bola):** subjek digunting dengan pinggiran kertas putih bergerigi, halftone koran, garis coretan tipis.
- **Referensi RUN EASY:** judul raksasa di belakang orang (kepala menutupi huruf).

Contoh hasil yang disetujui: `examples/` (carousel "Dari Aspal ke Tanah").

---

## 0. ATURAN WAJIB: tanya dulu, jangan langsung eksekusi

**Jangan menulis copy, memilih foto, atau me-render apa pun sebelum user menjawab pertanyaan isi.** User ini ingin ditanya dulu untuk isi carousel dan sebelum setiap revisi dieksekusi.

Urutan kerja:
1. **Tanya isi** (sekali, ringkas, satu pesan). Pakai daftar di bawah, sesuaikan dengan jenis konten.
2. **Kirim storyboard teks** (tabel slide: judul, teks, foto yang dipakai, efek) dan **tunggu persetujuan**.
3. Baru render. Kirim PNG + caption + ZIP.
4. Revisi: tulis dulu apa yang akan diubah, tunggu "oke", baru eksekusi.

Pertanyaan isi (umum):
- Topik / tujuan carousel, dan akun mana: @cindul47 (lari/trail) atau @gravel_cindul (gravel).
- Jumlah slide (default 6, maksimal 10).
- Data/fakta yang boleh ditulis (angka, nama event, lokasi, tanggal). **Jangan pernah mengarang angka, nama event, jarak, waktu, atau lokasi.** Kalau data belum ada, tanya. Kalau user tidak ada, pakai `[placeholder]` yang jelas dan sebutkan.
- Foto mana untuk slide mana (atau boleh dipilihkan). Ada foto yang tidak boleh dipakai?
- Nada bahasa (default: santai, "gue/lu" boleh, Indonesia campur istilah lari).
- CTA slide terakhir (tag temen, save, part 2, link bio, dll).

Pertanyaan tambahan untuk **Recap tahunan (mis. Recap 2026)**:
- Angka utama setahun: total jarak (km), total waktu/jam, total elevasi, jumlah aktivitas/hari lari, total gowes (km) bila digabung.
- Bulan terbaik/terburuk, PR (5K/10K/HM/FM) dan tanggalnya.
- Event/race yang diikuti (nama resmi, jarak, hasil/finish time), mana yang paling berkesan.
- Momen personal (cedera, comeback, lari bareng anak/komunitas, tempat baru).
- Brand/kolaborasi yang boleh disebut.
- Target / pesan untuk 2027.
- Sumber data (Strava/Garmin/Polar). Screenshot boleh, nanti dibaca angkanya dan dikonfirmasi ulang ke user.

---

## 1. Brand

| Token | Hex | Peran |
|---|---|---|
| Lime | `#d4f23c` | Judul utama, angka, garis elevasi, ✳, label |
| Ink | `#111311` | Teks di atas lime, label hitam, bayangan |
| Charcoal | `#1a1c19` | Latar slide gelap polos (+ grain) |
| Putih kertas | `#f2f2ec` / `#f6f6f0` | Teks di atas foto, pinggiran cut-out, label putih |

- Handle: `@cindul47` (lari, trail, recap pribadi), `@gravel_cindul` (konten sepeda). Tanyakan bila ragu.
- Bio identitas: "Kreator lari & gravel ride · Bandung", "ASN: Anak Strava Nich."
- Tidak ada warna lain selain warna asli foto.

## 2. Tipografi

| Peran | Font | Ukuran (1080×1350) |
|---|---|---|
| Judul utama / kata kunci / angka | **Anton**, KAPITAL | 250–400 px (cover/kata kunci), 90–200 px (judul kedua) |
| Tulisan tangan (sub-judul, komentar) | **Caveat Brush**, huruf kecil | 90–150 px, miring −3° s/d −6° |
| Info kecil, meta, pil, label | **Poppins** Medium/SemiBold/Bold | meta 19 px kapital; pil 24 px; label 28 px; angka info 46 px Bold |

Hierarki per slide (wajib): **1 judul Anton → 1 brush/sub → info kecil/pil**. Maksimal 1 judul raksasa per slide.

## 3. Efek (pilih 1–2 efek utama per slide, jangan semuanya)

1. **Teks di belakang orang (masking):** judul Anton raksasa → cut-out subjek di atasnya, kepala/tangan menutupi 15–30% bagian bawah huruf. Kata tetap harus terbaca (cek: kalau lebih dari 1 huruf hilang total, turunkan subjek atau kecilkan).
2. **Masking foto yang sama:** latar = foto utuh, lalu judul, lalu `same_photo_subject()` dari foto yang sama di atasnya. Orang terlihat "keluar" dari teks.
3. **Paper cut-out:** `paper_cut()` (warna atau hitam-putih) dengan pinggiran kertas 18–26 px, drop shadow, rotasi ±2–5°.
4. **Foto di dalam huruf:** kelas `.clip` dengan foto tekstur (tanah, jalan, langit, rumput) + bayangan Anton ink offset 10 px di belakangnya.
5. **Halftone:** `halftone_cut()` (titik hitam di kertas) untuk latar terang/lime; `dots_silhouette()` (titik putih) untuk latar charcoal.
6. **Foto tempel/kolase:** `torn_photo()` 2–3 foto bertumpuk, rotasi berbeda (−7° s/d +6°), satu boleh hitam-putih.
7. **Latar foto:** `grain(motion(...))` untuk kesan bergerak; `grain()` saja untuk lanskap. Gelapkan secukupnya agar teks putih/lime kontras.

**1 slide boleh pakai 1–3 foto.** Foto lanskap/langit/tekstur cocok jadi latar; foto orang cocok jadi cut-out.

## 4. Komponen tetap

- **Meta atas** (Poppins 19 px kapital, 2–3 kolom): judul seri / fase / nomor. Isinya berubah per slide.
- **Footer**: handle kiri, `n/total` kanan (bottom 46 px).
- **Garis elevasi** lime (ink di slide lime), 5 px, **satu path bersambung** untuk semua slide (`elevation()`), di-translate −1080×i. Bentuknya ikut cerita: datar = santai/jalan raya, naik = tanjakan/progres, puncak = highlight, turun = penutup. Untuk recap: bisa naik mengikuti progres jarak per bulan.
- **Pil ✳** semi transparan, **label kotak** (lime / putih / hitam-lime) miring ±1–3°, **CTA oval** hanya di slide terakhir.
- Slide lime polos diselipkan 1× per 4–6 slide sebagai jeda (pakai crumple 16% multiply).

## 5. Tata letak: acak tapi tetap berhierarki

- **Jangan meniru posisi referensi** (mis. pil selalu di kanan atas). Posisi judul berganti antar slide: kiri-atas, kanan, tengah, bawah.
- Pil, label, ✳, dan coretan **tidak boleh di titik yang sama dua slide berturut-turut**. Tempelkan ke objek di foto (helm, sepatu, papan, jalan) bila bisa.
- Pil maks. 2–3 per slide; selalu lebih kecil dari brush/sub-judul.
- Margin aman 60–70 px. Jangan menutupi wajah, kata kunci judul, footer, CTA, atau angka penting.
- Brush/teks putih jangan diletakkan di atas kertas putih cut-out; kalau tumpang tindih, pakai lime + stroke ink 3 px.
- Garis elevasi di belakang cut-out (z-index di bawah subjek) kecuali di slide tanpa subjek.

## 6. Template alur

**Cerita/perjalanan (6 slide):** Cover masking → fase 1 (kolase) → fase 2 (charcoal + halftone + foto dalam huruf) → klimaks (masking foto yang sama) → jeda lime (kolase komunitas) → penutup + CTA oval.

**Recap tahunan (7–9 slide), isi WAJIB dari data user:**
1. Cover: "RECAP 2026" Anton raksasa di belakang cut-out + brush kalimat pembuka.
2. Angka besar: total km (`.big-num` 300–400 px) + 2–3 angka pendukung (`.info`).
3. Grafik bulan: garis elevasi = jarak per bulan (opsional label bulan terbaik).
4–6. Momen/event: tiap slide 1 momen, 1–3 foto, nama event & hasil persis dari user.
7. Slide lime: komunitas / orang-orang / terima kasih.
8. Penutup: target 2027 + CTA oval.

## 7. Cara membuat

Folder kerja di scratchpad, misal `<scratch>/carousel-<topik>/`.

```bash
bash <skill>/scripts/fonts.sh            # unduh Anton, Caveat Brush, Poppins ke ./fonts
pip install -q rembg onnxruntime         # sekali; model hapus-latar diunduh otomatis
```

Build script per carousel (contoh singkat):
```python
import sys; sys.path.insert(0, '<skill>/scripts')
from carousel_lib import *
remove_bg('p10.jpg', 'c10.png')                       # cek hasilnya secara visual!
grain(fit('p20.jpg', .55), 10, .5, .62).save('b1.jpg', quality=90)
paper_cut('c10.png', 's1_cut.png', 450, border=24, mode='bw')
torn_photo('p11.jpg', 's2_a.png', 520, 640, .55)
dots_silhouette('c21.png', 's3_dots.png', 470)
same_photo_subject('c18.png', 's4_subj.png', .55)      # pasangan fit('p18.jpg', .55)
elevation('elev.txt', 6, [(0,0),(0,0),(0,0),(0,-300),(-300,-300),(-300,0)])
```
Lalu salin `scripts/template.html` → `slides.html`, ganti `ELEV_PATH` dengan isi `elev.txt`, susun slide, render:
```bash
node <skill>/scripts/render.js slides.html .
```
Gabungkan semua PNG jadi satu lembar kontak (PIL) dan **cek visual** sebelum dikirim.

## 8. QA sebelum kirim

- [ ] Semua teks terbaca, tidak ada kata judul yang hilang lebih dari 1 huruf karena tertutup subjek.
- [ ] Tidak ada teks putih di atas kertas putih, footer/handle tidak tertutup.
- [ ] Hasil hapus-latar rapi (ban, tangan, tongkat tidak terpotong aneh). Kalau ada potongan terpisah, geser ke luar frame atau ganti foto.
- [ ] Logo pihak ketiga di foto tidak ditonjolkan, kecuali diminta user.
- [ ] Semua angka, nama event, tanggal, lokasi berasal dari user. Placeholder ditandai `[...]` dan disebutkan.
- [ ] Posisi pil/label berbeda antar slide; garis elevasi menyambung saat di-swipe.
- [ ] Kirim: semua PNG (1080×1350), `caption.txt`, satu ZIP.

## 9. Caption

```
[Hook = judul cover, 1 kalimat]

[Cerita 2–4 kalimat santai, pakai data dari user.]

📌 [poin 1]
📌 [poin 2]
📌 [poin 3]

[CTA: tag temen / save / part 2]

#hashtag (6–10, campur umum & niche: #trailrun #runnerbandung #anakstrava ...)
```
Hindari klise "unlock", "level up", tanda pisah panjang, dan emoji berlebihan di dalam desain.
