# Free AI upscaling (started 25 December)

The films were made at 720p and first only stretched to 1080p. The creator saw it. They are now rebuilt with Real-ESRGAN (free, on this machine, no Higgsfield credits).

1. Weights from github.com/xinntao/Real-ESRGAN release v0.2.5.0 (`realesr-general-x4v3.pth` as `m/g.pth`, `realesr-general-wdn-x4v3.pth` as `m/w.pth`); `pip install torch` (CPU).
2. `order` = films in posting order. `dl.sh` fetches the finished films from Buffer to `src/`. `work.py` writes `out/KEY.mp4`, about 25 minutes a film. `keep.sh` keeps it going.
3. `trim.json` = seconds cut from slow openings.
4. Check each film against the old one, upload it to Buffer, run `swap.py KEY ASSET`, then put the new asset into every post already booked. Keep captions, tags and collaborators; send the cover time and title again.

In posts.json, `upscaled: true` marks a finished film. Do not post a film without it if its upscaled version can be ready in time.
