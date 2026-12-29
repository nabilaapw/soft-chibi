#!/bin/sh
# For a single, already framed avatar with a transparent exterior.
set -eu
if [ "$#" -ne 2 ] || [ "$1" = "$2" ]; then echo "Usage: sh scripts/circle.sh input.png avatar.png" >&2; exit 2; fi
command -v magick >/dev/null || { echo "Requires ImageMagick 7" >&2; exit 1; }
box=$(magick "$1" -alpha extract -threshold 50% -format '%@' info:)
case "$box" in 0x*|"") echo "Need an isolated opaque badge on transparent surroundings" >&2; exit 1;; esac
# Fit the full artwork inside an opaque, circular pastel rim.
magick "$1" -crop "$box" +repage -resize '930x930' -gravity center -background "${RIM_COLOR:-#efddcf}" -extent 1024x1024 -alpha remove -alpha off \
  \( -size 4096x4096 xc:black -fill white -draw 'circle 2047.5,2047.5 3927.5,2047.5' -filter box -resize 1024x1024 -alpha off \) \
  -compose CopyOpacity -composite -depth 8 "PNG32:$2"
