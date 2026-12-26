#!/usr/bin/env bash
# mesin/final.sh NAMA EKOR : render final ukuran penuh, isi ulang yang bolong, gabung tanpa suara. Jalanin sebagai job latar belakang
cd "$(dirname "$0")/.."
for i in 1 2;do mesin/film.sh out/$1 6 1 $2 4;done > out/$1.log 2>&1
${PY:-python3} film/gabung_diam.py out/$1 out/$1-diam.mp4 >> out/$1.log 2>&1; touch out/$1.beres
