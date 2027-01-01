# Tutoriel vidéo — Stéthophone (DIY expert, François DUSSAUD / Sys69)

## Livrables
- `build/stethophone_tuto.mp4` — vidéo tutorielle **1080×1080 (1:1)**, 63,6 s, H.264 + AAC : page d'intro, 8 photos, page de fin.
- `build/stethophone_tuto_Youtube_Short.mp4` — version **1080×1920 (vertical, Youtube Short)**, 63,6 s, mêmes diapos centrées sur fond bleu nuit, logo en haut à gauche.
- `slides_short/` — les 10 diapos verticales (1080×1920).
- `slides/` — les 9 diapos individuelles (1080×1080).
- `assets/music_8bit.mp3` — musique 8-bit fournie (libre de droit), utilisée comme piste audio.

## Charte appliquée (Archive de Marque Sys69)
- Fond bleu nuit `#0B192C`, accents cyan `#2D89B8`, texte clair `#F4F7FA`.
- Titres **Inter**, technique **JetBrains Mono**.
- Logo Sys69 en cartouche blanc à coins arrondis, en haut à gauche sur **toutes** les diapos.
- Texte uniquement sur intro et fin : « Stéthophone / DIY - Expert / François DUSSAUD / Sys69 ».

## Régénération
```bash
python3 make_slides.py   # diapos 1:1 -> slides/
# assemblage ffmpeg (xfade 0,6 s) + assets/music_8bit.mp3 en audio
```
