#!/usr/bin/env bash
# alat/coba.sh SETS "x:12.5,12.6;B:25.0" NAMA [kolom] [lebar] : gambar diam kecil buat ngecek kamera, hasilnya out/NAMA.jpg
cd "$(dirname "$0")/.."; [ -f cepat.env ] && . ./cepat.env; rm -rf out/$3; mkdir -p out
FILM=utuh SETS=$1 node film/shoot3.cjs 2 .3 out/$3 "$2" 2>&1 | grep -E "ERR|frames|tempel: "; ${PY:-python3} alat/lembar.py out/$3 out/$3.jpg ${4:-14} ${5:-140}
