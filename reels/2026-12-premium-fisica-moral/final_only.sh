cd "$(dirname "$0")"; END=31.90
# grade + text + voice
ffmpeg -y -v error -i seg/body.mp4 -i voz.wav -filter_complex "[0:v]eq=brightness=-0.05:saturation=0.92:contrast=1.05,colorbalance=rs=0.03:bs=-0.02:rh=0.02,vignette=PI/5,noise=alls=7:allf=t,ass=premium.ass,fade=t=out:st=$(python3 -c "print($END-0.5)"):d=0.5,format=yuv420p[v];[1:a]apad,atrim=0:$END,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,aformat=channel_layouts=stereo,afade=t=out:st=$(python3 -c "print($END-0.4)"):d=0.4[a]" -map "[v]" -map "[a]" -t $END -c:v libx264 -preset slow -crf 17 -maxrate 12M -bufsize 24M -c:a aac -b:a 192k -movflags +faststart final_hd.mp4
# IG review (<10MB)
ffmpeg -y -v error -i final_hd.mp4 -c:v libx264 -b:v 2200k -maxrate 2600k -bufsize 4M -c:a aac -b:a 128k -movflags +faststart final_ig.mp4
ls -la final_hd.mp4 final_ig.mp4
