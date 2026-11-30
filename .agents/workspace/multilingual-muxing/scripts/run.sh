#!/usr/bin/env bash
# Experimento aislado ehangor 1.4.2 (§117-§119). Material sintético; sin red.
# Uso: run.sh <carpeta-de-datos>. Escribe el registro en stdout.
set -u -o pipefail
S="$(cd "$(dirname "$0")" && pwd)"; D="$1"; cd "$D" || exit 2
FF="ffmpeg -hide_banner -loglevel error -y"
ph() { # hash de paquetes de una pista (sin decodificar)
  ffmpeg -hide_banner -loglevel error -i "$1" -map "0:$2" -c copy -f hash -hash sha256 - 2>/dev/null | sed 's/^SHA256=//'
}
probe() { ffprobe -v error -show_entries stream=index,codec_name,codec_type,start_time:stream_tags=language,title:stream_disposition=default -of compact "$1"; }
rc() { echo "exit=$?"; }

echo "## entorno"; ffmpeg -hide_banner -version | head -1; ffprobe -hide_banner -version | head -1
ffmpeg -hide_banner -buildconf | grep -E -- '--enable-(gpl|libass|libx264|version3)' | tr -s ' '

echo "## E1 material sintético (mismas órdenes que 1.4.1)"
$FF -f lavfi -i testsrc=size=320x240:rate=25:duration=5 -f lavfi -i sine=frequency=440:sample_rate=48000:duration=5 \
  -c:v libx264 -preset ultrafast -pix_fmt yuv420p -c:a aac -b:a 96k -shortest original.mp4; rc
$FF -f lavfi -i sine=frequency=660:sample_rate=48000:duration=5 -c:a aac -b:a 96k dub-es.m4a; rc
$FF -f lavfi -i sine=frequency=880:sample_rate=48000:duration=5 -c:a aac -b:a 96k dub-es-r2.m4a; rc
cat > es.srt <<'EOF'
1
00:00:00,500 --> 00:00:02,000
Hola, <i>bienvenidos</i> a la <b>conferencia</b>.

2
00:00:02,500 --> 00:00:04,500
<font color="#ffff00">Término técnico:</font> multiplexación.
EOF
cat > en.srt <<'EOF'
1
00:00:00,500 --> 00:00:02,000
Hello, welcome to the lecture.

2
00:00:02,500 --> 00:00:04,500
Technical term: multiplexing.
EOF
cat > es.ass <<'EOF'
[Script Info]
ScriptType: v4.00+
PlayResX: 320
PlayResY: 240

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Arial,16,&H00FFFFFF,&H000000FF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,1,0,2,10,10,10,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,0:00:00.50,0:00:02.00,Default,Ponente,0,0,0,,{\an8}Hola, bienvenidos
Dialogue: 0,0:00:02.50,0:00:04.50,Default,Ponente,0,0,0,,{\pos(160,120)}multiplexación
EOF
# Subtítulo bilingüe en un solo archivo: dos líneas por evento (original arriba, traducción abajo)
python3 -I - <<'EOF'
import re
def ev(p):
    t=open(p,encoding='utf-8').read().strip().split('\n\n'); return [b.split('\n',2) for b in t]
en, es = ev('en.srt'), ev('es.srt')
strip=lambda s: re.sub(r'<[^>]+>','',s)
with open('bilingual.srt','w',encoding='utf-8') as f:
    for (n,t,a),(_,t2,b) in zip(en,es):
        assert t==t2; f.write(f"{n}\n{t}\n{a}\n{strip(b)}\n\n")
EOF
sha256sum original.mp4 dub-es.m4a dub-es-r2.m4a es.srt en.srt es.ass bilingual.srt > inputs.sha
cat inputs.sha
echo "-- hash de paquetes de las entradas (comparables con 1.4.1)"
echo "original v:0 $(ph original.mp4 v:0)"; echo "original a:0 $(ph original.mp4 a:0)"; echo "dub-es a:0 $(ph dub-es.m4a a:0)"

echo "## E2 SRT con estilos: MKV (copy) frente a MP4 (mov_text); extracción de vuelta a SRT"
$FF -i original.mp4 -i es.srt -map 0 -map 1 -c copy -metadata:s:s:0 language=spa e2.mkv; rc
$FF -i original.mp4 -i es.srt -map 0 -map 1 -c copy -c:s mov_text -metadata:s:s:0 language=spa e2.mp4; rc
$FF -i e2.mkv -map 0:s:0 -c copy e2-from-mkv.srt; rc
$FF -i e2.mp4 -map 0:s:0 -c:s srt e2-from-mp4.srt; rc
echo "-- diff es.srt e2-from-mkv.srt"; diff es.srt e2-from-mkv.srt; echo "diff_rc=$?"
echo "-- diff es.srt e2-from-mp4.srt"; diff es.srt e2-from-mp4.srt; echo "diff_rc=$?"

echo "## E3 ASS con posición: MKV (copy) frente a MP4 (mov_text)"
$FF -i original.mp4 -i es.ass -map 0 -map 1 -c copy e3.mkv; rc
$FF -i e3.mkv -map 0:s:0 -c copy e3-from-mkv.ass; rc
echo "-- líneas Dialogue extraídas de MKV:"; grep '^Dialogue' e3-from-mkv.ass
$FF -i original.mp4 -i es.ass -map 0 -map 1 -c copy -c:s mov_text e3.mp4; rc
$FF -i e3.mp4 -map 0:s:0 -c:s ass e3-from-mp4.ass; rc
echo "-- líneas Dialogue extraídas de MP4:"; grep '^Dialogue' e3-from-mp4.ass

echo "## E4 bilingüe: (a) dos pistas seleccionables; (b) un archivo bilingüe; (c) quemado (hard)"
$FF -i original.mp4 -i en.srt -i es.srt -map 0 -map 1 -map 2 -c copy \
  -metadata:s:s:0 language=eng -metadata:s:s:1 language=spa e4a.mkv; rc
probe e4a.mkv
$FF -i original.mp4 -i bilingual.srt -map 0 -map 1 -c copy -metadata:s:s:0 language=mul -metadata:s:s:0 title="en+es" e4b.mkv; rc
probe e4b.mkv
s=$(date +%s.%N); $FF -i original.mp4 -vf "subtitles=bilingual.srt" -c:v libx264 -preset ultrafast -pix_fmt yuv420p -c:a copy e4c-burned.mp4; r=$?; e=$(date +%s.%N)
echo "exit=$r burn_seconds=$(python3 -I -c "print(round($e-$s,3))")"
s=$(date +%s.%N); $FF -i original.mp4 -i bilingual.srt -map 0 -map 1 -c copy e4b-copy.mkv; r=$?; e=$(date +%s.%N)
echo "exit=$r copy_seconds=$(python3 -I -c "print(round($e-$s,3))")"
echo "e4c v:0 $(ph e4c-burned.mp4 v:0)"; echo "e4c a:0 $(ph e4c-burned.mp4 a:0)"
probe e4c-burned.mp4

echo "## E5 asociar audio externo con desfase sin recodificar (-itsoffset)"
$FF -i original.mp4 -itsoffset 0.25 -i dub-es.m4a -map 0:v -map 0:a -map 1:a -c copy \
  -metadata:s:a:1 language=spa e5.mkv; rc
probe e5.mkv
echo "e5 a:1 $(ph e5.mkv a:1)"

echo "## E6 remultiplexación MKV->MP4 con todas las pistas (subtítulos convertidos)"
$FF -i original.mp4 -i dub-es.m4a -i en.srt -i es.srt -map 0:v -map 0:a -map 1:a -map 2 -map 3 -c copy \
  -metadata:s:a:0 language=eng -metadata:s:a:1 language=spa -metadata:s:s:0 language=eng -metadata:s:s:1 language=spa \
  -disposition:a:1 0 multi.mkv; rc
$FF -i multi.mkv -map 0 -c copy -c:s mov_text multi-remux.mp4; rc
probe multi-remux.mp4
for t in v:0 a:0 a:1; do echo "multi.mkv $t $(ph multi.mkv $t) | multi-remux.mp4 $t $(ph multi-remux.mp4 $t)"; done

echo "## E7 revisión del doblaje: nuevo derivado a partir de un derivado, sin tocar el anterior"
cp multi.mkv multi.keep; sha256sum multi.mkv > e7-before.sha
$FF -i multi.mkv -i dub-es-r2.m4a -map 0 -map -0:a:1 -map 1:a -c copy \
  -metadata:s:a:1 language=spa -metadata:s:a:1 title="Doblaje generado (revisión 2)" multi-r2.mkv; rc
probe multi-r2.mkv
echo "multi-r2 v:0 $(ph multi-r2.mkv v:0)"; echo "multi-r2 a:1 $(ph multi-r2.mkv a:1)"; echo "dub-es-r2 a:0 $(ph dub-es-r2.m4a a:0)"
sha256sum -c e7-before.sha

echo "## E8 yt-dlp FFmpegEmbedSubtitlePP sobre una copia con un subtítulo ya incrustado"
cp e2.mkv e8.mkv; cp en.srt e8.en.srt
echo "antes: inode=$(stat -c %i e8.mkv) sha=$(sha256sum e8.mkv | cut -c1-16)"; probe e8.mkv
echo "salida_pp:"; "$2" -I "$S/embed_subs_pp.py" "$D/e8.mkv" "$D/e8.en.srt"; echo "py_exit=$?"
echo "después: inode=$(stat -c %i e8.mkv) sha=$(sha256sum e8.mkv | cut -c1-16)"; probe e8.mkv
ls e8.*

echo "## E9 primer paquete por pista (desplazamiento de marcas de tiempo)"
for f in original.mp4 multi.mkv multi-r2.mkv; do for s in 0 1 2 3 4; do p=$(ffprobe -v error -select_streams $s -show_entries packet=pts_time -of csv=p=0 -read_intervals "%+#1" $f 2>/dev/null | head -1 | tr -d ,); [ -n "$p" ] && echo "$f stream=$s first_pkt_pts=$p"; done; done
echo "## originales intactos"
sha256sum -c inputs.sha
echo "## SHA-256 de salidas"
sha256sum e2.mkv e2.mp4 e2-from-mkv.srt e2-from-mp4.srt e3.mkv e3.mp4 e4a.mkv e4b.mkv e4c-burned.mp4 e5.mkv multi.mkv multi-remux.mp4 multi-r2.mkv e8.mkv
