# overview sheets: 10 films each, numbered below the pictures. usage: overview.sh <folder>
for k in 0 1 2 3 4; do (in=(); f=""; for j in $(seq 1 10); do n=$(printf %02d $((k*10+j))); in+=(-i boards/$n.jpg); f+="[$((j-1))]scale=600:600:force_original_aspect_ratio=decrease,pad=620:660:(ow-iw)/2:5:white,drawtext=text='$n':x=20:y=618:fontsize=34:fontcolor=black[v$j];"; done
f+="[v1][v2][v3][v4][v5]hstack=5[a];[v6][v7][v8][v9][v10]hstack=5[b];[a][b]vstack"; ffmpeg -v error -y "${in[@]}" -filter_complex "$f" -frames:v 1 -q:v 4 "$1/overview-$((k+1)).jpg") & done; wait
