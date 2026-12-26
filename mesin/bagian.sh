#!/usr/bin/env bash
# mesin/bagian.sh DIR N SKALA "x:11.9,13.2:mata,x,y,sun:3" ["B:24.5,27:gelap,dark:2" ...] : cuma bagian yang berubah (adegan:dari,sampai:kelompok:proses)
cd "$(dirname "$0")/.."; . ./cepat.env; D=$1; N=$2; K=$3; shift 3; export D N K; mkdir -p "$D"; T0=$SECONDS
for a in "$@"; do IFS=: read -r s w g p <<< "$a"; for ((i=0;i<${p:-1};i++)); do echo "$s:$w:$g:$i/${p:-1}"; done; done | nice -n 5 xargs -P 4 -I{} bash -c 'IFS=: read -r S W G Q <<< "{}"; ONLY=$S FR=$W FILM=utuh SETS=$G node film/shoot3.cjs $N $K $D all:30:$Q > $D/log-$S-${W%,*}-${Q%/*}.txt 2>&1'
echo "SELESAI $(ls $D/*.jpg | wc -l) gambar, $((SECONDS-T0)) detik"; tail -qn1 $D/log-*.txt
