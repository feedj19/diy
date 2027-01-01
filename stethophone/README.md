# Tutoriel vidéo — Stéthophone (DIY expert, François DUSSAUD / Sys69)

## Livrables
- `stethophone/build/stethophone_tuto.mp4` — vidéo tutorielle 1920×1080 (H.264 + AAC), 76,6 s, 10 diapos avec fondus enchaînés et musique Lo-Fi 8-bit.
- `stethophone/slides/slide01..10.png` — les 10 diapos individuelles (1920×1080).
- `stethophone/build/music_lofi_8bit.wav` — piste musicale Lo-Fi 8-bit générée (126 BPM, boucle chiptune + crépitement vinyle).

## Charte appliquée (Archive de Marque Sys69)
- Fond bleu nuit `#0B192C`, accents cyan `#2D89B8` / acier `#1B6B93`, texte clair `#F4F7FA`.
- Titres **Inter**, corps **IBM Plex Sans**, éléments techniques **JetBrains Mono**.
- Logo Sys69 en cartouche blanc à coins arrondis, en haut à gauche sur toutes les diapos (photos comprises).
- Diapo 1 : « DIY - expert / Stéthophone / François DUSSAUD / Sys69 ».

## Régénération
```bash
python3 make_slides.py   # diapos -> slides/
python3 make_music.py    # musique -> stethophone/build/music_lofi_8bit.wav
# assemblage ffmpeg (voir build/filter.txt généré par le script d'assemblage)
```
