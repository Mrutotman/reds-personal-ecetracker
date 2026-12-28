# Solutions made with FFmpeg (the students use Audacity, DaVinci Resolve, OBS). Run in the lab folder after make_media.py
O=out; mkdir -p $O; F="ffmpeg -y -loglevel error"; X="-c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -r 30 -colorspace bt709 -color_primaries bt709 -color_trc bt709"; A="-c:a aac -b:a 192k -ar 48000 -ac 2"
$F -i media/file2.mpg -vf "bwdif=mode=send_frame,scale=1440:1080:in_color_matrix=bt470bg:out_color_matrix=bt709,setsar=1,pad=1920:1080:240:0,fps=30" $X $A -t 4 $O/delivery.mp4
$F -i voice.flac -af "adeclick=t=2,volume=enable='between(t,0,0.4)':volume=0,volume=enable='between(t,8.37,8.6)':volume=0,volume=enable='between(t,16.6,16.85)':volume=0,highpass=f=80:p=2,highpass=f=80:p=2,bandreject=f=60:w=10,bandreject=f=180:w=12,afftdn=nr=24:nf=-60,volume=19dB,alimiter=limit=0.8:level=0" $O/audio0.wav
G=$(python3 -c "import check;print(-23-check.loud('$O/audio0.wav')[0])"); $F -i $O/audio0.wav -af "volume=${G}dB,alimiter=limit=0.8:level=0" $O/audio.wav
L(){ echo "255*pow(clip((val/255-$1)/$2,0,1),0.8)"; }
$F -i media/chart.mp4 -vf "scale=in_color_matrix=bt709,format=rgb24,lutrgb=r='$(L .10 .576)':g='$(L .10 .688)':b='$(L .13 .80)',scale=out_color_matrix=bt709" $X $O/color.mp4
T="drawbox=x=0:y=540:w=700:h=120:color=0x102040@0.95:t=fill:enable='gte(t,1)',drawbox=x=20:y=560:w=420:h=24:color=white:t=fill:enable='gte(t,1)',drawbox=x=20:y=600:w=300:h=16:color=white:t=fill:enable='gte(t,1)'"
$F -loop 1 -i media/studio.png -i media/green.mp4 -filter_complex "[1:v]scale=in_color_matrix=bt709,format=rgba,chromakey=0x1BAA36:0.17:0.04,despill=type=green[k];[0:v]scale=1280:720[z];[z][k]overlay=shortest=1,$T,scale=out_color_matrix=bt709" $X $O/key.mp4
c(){ echo "-ss $2 -t $3 -i media/clip_$1.mp4"; }
$F $(c A 2 3) $(c C 1.5 2) $(c B 5 3) $(c E 0.33333 2) $(c D 6.66667 3) $(c C 1.5 1.5) $(c B 4.5 3.5) -filter_complex "[0:v][1:v][2:v][3:v][4:v]concat=n=5:v=1:a=0[v];[0:a][5:a][6:a][3:a][4:a]concat=n=5:v=0:a=1[a]" -map "[v]" -map "[a]" $X $A $O/edit.mp4
$F -i media/sport.mp4 -c:v libx264 -preset medium -b:v 1.5M -g 60 -pix_fmt yuv420p $O/encode.mp4
for n in A B C D E; do V=$(python3 -c "import check;print(-23-check.loud('media/clip_$n.mp4')[0])"); $F -i media/clip_$n.mp4 -c:v copy -af "volume=${V}dB" -c:a aac -ar 48000 -b:a 192k $O/n_$n.mp4; done
p(){ echo "-t $2 -i $O/n_$1.mp4"; }
$F $(p C 5) $(p A 10) $(p B 10) $(p D 5) $(p C 5) $(p E 10) $(p A 10) $(p D 5) -filter_complex "[0:v][0:a][1:v][1:a][2:v][2:a][3:v][3:a][4:v][4:a][5:v][5:a][6:v][6:a][7:v][7:a]concat=n=8:v=1:a=1[v][a]" -map "[v]" -map "[a]" $X $A -f mpegts $O/minute.ts
python3 - > $O/news.srt <<'P'
import check, textwrap
f=lambda t:"%02d:%02d:%02d,%03d"%(t//3600,t%3600//60,t%60,round(t%1*1000)%1000)
S=check.SPEECH; k=0
for i,t in enumerate(check.TEXT):
    a=S[i][0]; e=S[i+1][0]-.1 if i<5 else S[i][1]+.6; L=textwrap.wrap(t,37); m=t.find(',')+1; G=[L] if len(L)<3 else [textwrap.wrap(t[:m],37),textwrap.wrap(t[m:].strip(),37)]; n=[sum(map(len,g)) for g in G]
    for g,m in zip(G,n): k+=1; b=a+(e-S[i][0])*m/sum(n); print(k,f"{f(a)} --> {f(b-.07)}",*g,"",sep="\n"); a=b
P
cp $O/news.srt $O/program.srt
$F -loop 1 -t 27 -i media/studio.png -i media/green.mp4 $(c B 0 5) $(c A 0 5) $(c E 0 5) $(c C 0 5) -i $O/audio.wav -filter_complex "[1:v]scale=in_color_matrix=bt709,format=rgba,chromakey=0x1BAA36:0.17:0.04,despill=type=green[k];[0:v]scale=1280:720[z];[z][k]overlay=shortest=0,trim=0:26.6,tpad=stop_mode=clone:stop_duration=2,fps=30,$T,format=yuv420p,setpts=PTS-STARTPTS[s];[2:v][3:v][4:v][5:v]concat=n=4:v=1:a=0,setpts=PTS+3.9/TB[b];[s][b]overlay=enable='between(t,3.9,21.6)':eof_action=pass,scale=1920:1080:out_color_matrix=bt709[v]" -map "[v]" -map 6:a $X $A -t 26.2 $O/program.mp4
