[ -s src/$1.mp4 ] || { curl -sS -m 90 -o src/$1.tmp https://buffer-media-uploads.s3.amazonaws.com/69e28b22c3f39b8c8985ac6e/$3 && mv src/$1.tmp src/$1.mp4; }
