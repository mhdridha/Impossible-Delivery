#!/bin/bash
# Render kasar satu film dibagi beberapa proses. Pakai: bash alat/render_kasar.sh FILM KELUAR N SKALA PROSES FPS [adegan,adegan]
set -u; F=$1 O=$2 N=$3 S=$4 P=$5 FPS=$6; [ -n "${7:-}" ] && export ONLY=$7
mkdir -p "$O"; t=$(date +%s)
for i in $(seq 0 $((P-1))); do FILM=$F nice -n 5 node film/shoot3.cjs $N $S $O all:$FPS:$i/$P > $O.log$i 2>&1 & done; wait
echo "selesai $(ls $O/*.jpg | wc -l) gambar, $(( $(date +%s)-t )) detik"; tail -qn1 $O.log*
