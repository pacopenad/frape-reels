#!/bin/bash
# premium composer: scenes -> grade -> ASS -> voice (no music)
set -e
cd "$(dirname "$0")"
END=31.90
# name start end source
SC=(
"puertas 0 4.40 /home/claude/ref/kling.mp4"
"fisica 4.40 9.26 /home/claude/ref/img1.png"
"casa 9.26 13.42 clips/casa.mp4"
"firma 13.42 17.52 clips/firma.mp4"
"boveda 17.52 19.26 clips/boveda.mp4"
"papeles 19.26 21.66 clips/papeles.mp4"
"ventana 21.66 26.62 clips/ventana.mp4"
)
mkdir -p seg; rm -f seg/list.txt
for s in "${SC[@]}"; do set -- $s; n=$1; a=$2; b=$3; src=$4
  D=$(python3 -c "print(round($b-$a,3))")
  if [[ "$src" == *.png || ! -f "$src" ]]; then
    [[ -f "$src" ]] || src=img/$n.png
    F=$(python3 -c "print(int($D*24)+2)")
    ffmpeg -y -v error -loop 1 -i "$src" -vf "scale=2160:-2,crop=2160:3840,zoompan=z='1.0+0.06*on/$F':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=$F:s=1080x1920:fps=24" -t $D -c:v libx264 -crf 12 -pix_fmt yuv420p seg/$n.mp4
  else
    SD=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$src")
    SP=$(python3 -c "print(max(1.0,$D/($SD-0.1)))")   # slow down only if clip too short
    ffmpeg -y -v error -i "$src" -vf "setpts=$SP*PTS,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=24,unsharp=5:5:0.5" -t $D -an -c:v libx264 -crf 12 -pix_fmt yuv420p seg/$n.mp4
  fi
  echo "file '$n.mp4'" >> seg/list.txt
done
OD=$(python3 -c "print(round($END-26.62,3))")
ffmpeg -y -v error -loop 1 -i outro_bg.png -vf "zoompan=z='1.0+0.02*on/120':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=200:s=1080x1920:fps=24,fade=t=in:st=0:d=0.5" -t $OD -c:v libx264 -crf 12 -pix_fmt yuv420p seg/outro.mp4
echo "file 'outro.mp4'" >> seg/list.txt
ffmpeg -y -v error -f concat -safe 0 -i seg/list.txt -c copy seg/body.mp4
# grade + text + voice
ffmpeg -y -v error -i seg/body.mp4 -i voz.wav -filter_complex "[0:v]eq=brightness=-0.05:saturation=0.92:contrast=1.05,colorbalance=rs=0.03:bs=-0.02:rh=0.02,vignette=PI/5,noise=alls=7:allf=t,ass=premium.ass,fade=t=out:st=$(python3 -c "print($END-0.5)"):d=0.5,format=yuv420p[v];[1:a]apad,atrim=0:$END,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,aformat=channel_layouts=stereo,afade=t=out:st=$(python3 -c "print($END-0.4)"):d=0.4[a]" -map "[v]" -map "[a]" -t $END -c:v libx264 -preset slow -crf 17 -maxrate 12M -bufsize 24M -c:a aac -b:a 192k -movflags +faststart final_hd.mp4
# IG review (<10MB)
ffmpeg -y -v error -i final_hd.mp4 -c:v libx264 -b:v 2200k -maxrate 2600k -bufsize 4M -c:a aac -b:a 128k -movflags +faststart final_ig.mp4
ls -la final_hd.mp4 final_ig.mp4
