# reel-cindul — kit style editing reel Cindul

Isi:
- `SKILL.md` — panduan style lengkap (aturan, palet, font, layout, komponen, alur kerja). Bisa dipasang sebagai skill Claude Code
  (taruh folder ini di `.claude/skills/reel-cindul/`).
- `scripts/reel_lib.py` — design system + semua komponen overlay.
- `scripts/render_reel.py` — renderer: hook → video utama + overlay → slide GPX → end card. Mode `board` & `render`.
- `scripts/audio_mix.py` — audio asli + backsound ducking + SFX, auto-gain ke -10 LUFS, limiter.
- `scripts/level_audio.py` — ratain level antar segmen.
- `scripts/gpx_parse.py` — GPX → ride.json + statistik + peringatan glitch ketinggian.
- `scripts/sfx_typewriter.py` — bunyi mesin tik sintetis.
- `config_contoh.json` — template config (isi angka & teks dari video/GPX kamu sendiri).
- `fonts/` — Anton, Inter, Caveat Brush, Caveat, Great Vibes, Aref Ruqaa (SIL Open Font License, lihat `fonts/OFL.txt`).
- `examples/` — contoh tiap komponen (dirender pakai latar polos, bukan footage).

Butuh: Python 3 + Pillow (dengan raqm buat huruf Arab) + numpy, ffmpeg. Transkrip: `pip install faster-whisper`.

```bash
# 1. siapin footage
ffmpeg -i src.mp4 -r 30 -vf "scale=1080:1920,format=yuv420p" -an -c:v libx264 -crf 14 base.mp4
python3 scripts/gpx_parse.py ride.gpx ride.json          # opsional — JANGAN commit gpx/ride.json

# 2. board dulu, kirim ke user
python3 scripts/render_reel.py config.json board

# 3. setelah user bilang "render"
python3 scripts/render_reel.py config.json render         # -> out.mp4, voice.wav, caps_out.json
python3 scripts/audio_mix.py --voice voice.wav --music lagu.mp3 --caps caps_out.json \
        --tail-from <angka TOTAL yang dicetak render> --out mix.wav
ffmpeg -i out.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart final.mp4
```

Field config: `hook.clips` [[in,out],..] detik di base.mp4 · `hook.texts` [[label, baris1, baris2],..] ·
`captions` [[start,end,teks]] · `tapes` [[start,end,teks,bg,fg,size,miring]] (warna: volt/red/cream/ink) ·
`giants` [[start,end,teks]] · `route.stops` + `route.windows` [[start,end,titik_fokus,progres_dari,progres_ke]] ·
`follow` {start,end,handle,label} · `stat_cards` [{start,end,label,rows:[[nilai,satuan]],dark}] ·
`gpx` {ride_json,dur,privacy_m,show_elevation,stats,marks} · `end` {dur,label,line1,line2,handle,sub}.
Semua waktu overlay = detik video utama (bukan detik output).
