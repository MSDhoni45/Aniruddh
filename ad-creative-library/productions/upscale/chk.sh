# chk.sh key : technical check and old/new crops
k=$1; t=$(python3 -c "import json;print(json.load(open('trim.json')).get('$k',0))")
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration,color_space,bit_rate -of csv=p=0 out/$k.mp4
stat -c %s out/$k.mp4
mkdir -p c; i=0; for s in 0.2 4 8.5 13 17.5 21; do i=$((i+1))
 o=$(python3 -c "print($s+$t)")
 ffmpeg -v error -y -ss $o -i src/$k.mp4 -frames:v 1 c/$k.a$i.png; ffmpeg -v error -y -ss $s -i out/$k.mp4 -frames:v 1 c/$k.b$i.png
 [ -f c/$k.a$i.png ] && [ -f c/$k.b$i.png ] && convert \( c/$k.a$i.png -gravity center -crop 640x620+0+150 +repage \) \( c/$k.b$i.png -gravity center -crop 640x620+0+150 +repage \) +append c/$k.p$i.png; done
convert \( c/$k.p1.png c/$k.p2.png c/$k.p3.png -append \) \( c/$k.p4.png c/$k.p5.png $( [ -f c/$k.p6.png ] && echo c/$k.p6.png) -append \) +append -quality 88 c/$k.jpg; rm -f c/$k.*.png
