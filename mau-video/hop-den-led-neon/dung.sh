# 1) hinh net du co  2) ghep 60 giay  3) nen nhe
. ./t.sh
W="1080 1920 14"; P="2830 1920 10"
(r N1 tat a01 $W; r N1 dem a02 $W; r F1 dem a10 $W; r S1 ngay a14 $W)&
(r N2 dem a03 $W; r N3 dem a04 $W; r F1 tat a09 $W)&
(r E1 ngay a06 $W; r E1 dem a07 $W; r N4 dem a13 $W)&
(r P1 dem a11 $P; r P2 dem a12 $P)& wait
../venv/bin/python ghep.py anh
for k in 0 1 2 3; do ../venv/bin/python ghep.py $k & done; wait
for k in 0 1 2 3; do echo "file 'p$k.mp4'"; done > ds.txt
ffmpeg -v error -y -f concat -i ds.txt -f lavfi -i anullsrc=r=44100:cl=stereo -map 0:v -map 1:a -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -c:a aac -b:a 64k -t 60 -movflags +faststart video-hop-den-led-neon.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames:format=duration,size -of compact video-hop-den-led-neon.mp4
