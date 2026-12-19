#!/usr/bin/env bash
# Download the carousel fonts into ./fonts (run from the carousel work folder).
set -e; mkdir -p fonts; cd fonts
B=https://raw.githubusercontent.com/google/fonts/main/ofl
curl -sfLO $B/anton/Anton-Regular.ttf
curl -sfLO $B/caveatbrush/CaveatBrush-Regular.ttf
for w in Medium SemiBold Bold; do curl -sfLO $B/poppins/Poppins-$w.ttf; done
ls
