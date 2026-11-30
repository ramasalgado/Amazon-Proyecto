#!/bin/sh
# conv.sh NOMBRE ANCHO  -> clips/NOMBRE/f/0001.jpg a 30 fps
N=$1; W=$2; D=clips/$N; rm -rf $D/f; mkdir -p $D/f
ffmpeg -v error -f concat -safe 0 -i $D/list.txt -vf "fps=30,scale=$W:-2" -q:v 3 $D/f/%05d.jpg
echo "$N: $(ls $D/f | wc -l) cuadros"
