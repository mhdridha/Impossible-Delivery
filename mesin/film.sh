#!/usr/bin/env bash
# mesin/film.sh DIR N SKALA EKOR [PROSES] : film utuh. EKOR = detik kamera masuk lubang kotak di adegan B (butuh dua dunia sekaligus), episode 1 = 28.08
# gambar yang udah ada dilewati, jadi aman dilanjutin kalau putus
cd "$(dirname "$0")/.."; . ./cepat.env; D=$1; N=$2; K=$3; E=$4; export D N K; mkdir -p "$D"; T0=$SECONDS
S=m1,m2,Q,C,E,F,G
cat <<L | nice -n 5 xargs -P ${5:-4} -L1 bash -c 'n=$0; ONLY=${1#-} FR=$2 FILM=utuh SETS=$3 node film/shoot3.cjs $N $K $D all:30:$4 > $D/log-$n.txt 2>&1'
dok0 - -1,999 dok 0/3
hook0 - -1,999 hook 0/2
b0 B -1,$E gelap,dark 0/2
g0 $S -1,999 gelap,dark 0/2
dok1 - -1,999 dok 1/3
hook1 - -1,999 hook 1/2
b1 B -1,$E gelap,dark 1/2
g1 $S -1,999 gelap,dark 1/2
dok2 - -1,999 dok 2/3
mata0 - -1,999 mata,x,y,sun 0/2
mata1 - -1,999 mata,x,y,sun 1/2
kelas - -1,999 kelas,dock 0/1
ekor B $E,999 gelap,dark,dok 0/1
L
echo "SELESAI $(ls $D/*.jpg | wc -l) gambar, $((SECONDS-T0)) detik"; tail -qn1 $D/log-*.txt
