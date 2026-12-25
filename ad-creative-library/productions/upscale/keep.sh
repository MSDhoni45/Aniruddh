# keeps the upscaler going past the 2h limit of one background command
while [ $(ls out/*.mp4 2>/dev/null | grep -vc part) -lt 61 ]; do pgrep -f 'python3 work.py' >/dev/null || python3 work.py >> work.log 2>&1; sleep 30; done
