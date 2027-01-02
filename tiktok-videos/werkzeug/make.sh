#!/bin/bash
# Im Ordner eines Videos starten (script.py, events.json, sfx.py, plan.py, mitte.js):
#   make.sh ton | bild DATEI.png ZEIT... | film NAME | pruefen
set -e; W="$(cd "$(dirname "$0")" && pwd)"; export NM=v
baue(){ ln -sfn "$W/node_modules" node_modules; cp "$W/lib.js" .; cat "$W/kopf.js" "$W/bausteine.js" mitte.js "$W/fuss.js" > film.js; }
case "$1" in
 stimme) python3 "$W/voice.py" ${STIMME:-16} v ${TEMPO:-1.12} 2>&1 | grep -v -i -E "sandbox|sherpa";;
 musik) python3 "$W/musik.py" v; ffmpeg -y -v error -i raw_s.wav -af loudnorm=I=-14:TP=-1.3:LRA=11 -ar 48000 mix.wav;;
 ton) "$0" stimme; "$0" musik;;
 bild) baue; shift; node film.js stills "$@";;
 film) baue; N=$(python3 -c "import json;print(int((json.load(open('time_v.json'))['end']+3.2)*30))"); H=$((N/2)); rm -f v_0*.mp4
  node film.js teil 0 $H & node film.js teil $H 99999 & wait
  printf "file v_00000.mp4\nfile v_%05d.mp4\n" $H > l.txt
  ffmpeg -y -v error -f concat -i l.txt -i mix.wav -map 0:v -map 1:a -c:v libx264 -crf 23 -preset fast -maxrate 6M -bufsize 12M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -shortest -movflags +faststart "$2.mp4"; ls -la "$2.mp4";;
 ersetzen) ffmpeg -y -v error -i "$2.mp4" -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart neu_.mp4; mv neu_.mp4 "$2.mp4";;
 pruefen) python3 "$W/pruefen.py" 2>/dev/null;;
esac
