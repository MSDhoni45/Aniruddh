# Free AI upscaling (started 25 December)

The films were made at 720p and first only stretched to 1080p. The creator saw it. They are now rebuilt with Real-ESRGAN (free, on this machine, no Higgsfield credits).

1. Weights from github.com/xinntao/Real-ESRGAN release v0.2.5.0 (`realesr-general-x4v3.pth` as `m/g.pth`, `realesr-general-wdn-x4v3.pth` as `m/w.pth`); `pip install torch` (CPU).
2. `order` = films in posting order. `dl.sh` fetches the finished films from Buffer to `src/`. `work.py` writes `out/KEY.mp4`, about 25 minutes a film. `keep.sh` keeps it going.
3. `trim.json` = seconds cut from slow openings.
4. Check each film against the old one, upload it to Buffer, run `swap.py KEY ASSET`, then put the new asset into every post already booked. Keep captions, tags and collaborators; send the cover time and title again.

In posts.json, `upscaled: true` marks a finished film. Do not post a film without it if its upscaled version can be ready in time.

## Extra checks added 25 December (do these on every film before uploading)
- `python3 loc.py KEY out/KEY.mp4` compares the whole film with the approved final, area by area. Above about 20 means something
  is missing or different: Dyson scored 37 because its source had no brand name. Look at the worst frames; fine texture scores up to 16.
- `picklib.py` now refuses a source that differs from the approved final and falls back to the final itself.
- Look at one full frame of any fine pattern (fabric, mesh, tiles). The upscaler turned the Levi's denim sea into netting, so its
  first 3.5 s keep 70% of the approved picture. Correct such shots the same way (ffmpeg blend with `enable`).
- After a trimmed opening, `loc.py` can be one frame out of step and score very high; rerun it with a third argument 0.0416 s less than the trim (Nike: 2.5584).

The cloud computer sleeps when the session is idle and stops the upscaler. Always keep a background watcher running next to it, and book posts well ahead.
