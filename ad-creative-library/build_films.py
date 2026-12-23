"""Check brand-films.jsonl and rebuild the readable brand-films.md. Run after editing the .jsonl."""
import json
R = [json.loads(l) for l in open('brand-films.jsonl', encoding='utf8')]
assert len({r['handle'] for r in R}) == len(R)
B = {}
for l in open('brands.jsonl', encoding='utf8'):
    b = json.loads(l); B[b['brand']] = b['group']
assert all(r['brand'] in B for r in R)
o = ['# Brand films, observed frame by frame', '',
     f'{len(R)} films, one per brand, from each brand\'s own Instagram page. Built from `brand-films.jsonl` by `build_films.py`; edit the .jsonl.',
     'Quality is an editorial 1-5 score as an advert reference. Times are in seconds. Product share is an estimate by eye.', '',
     '## Study these first (5 out of 5)', '', '| Brand | Length | Avg shot | Idea |', '|---|---|---|---|']
c = lambda s: s.replace('|', '/').replace('\n', ' ')
for r in R:
    if r['quality'] == 5: o.append(f"| [{r['brand']}]({r['url']}) | {r['seconds']} s | {r['avg_shot']} s | {c(r['idea'])} |")
g = None
for r in sorted(R, key=lambda r: (B[r['brand']], r['brand'].lower())):
    if B[r['brand']] != g: g = B[r['brand']]; o += ['', f'## {g}']
    o += ['', f"### {r['brand']} ({r['quality']}/5)",
          f"[Film]({r['url']}), posted {r['posted']}, {r['seconds']} s, {r['type']}, {r['shots_measured']} shots measured (avg {r['avg_shot']} s), viewed at {r['frames_per_s_viewed']} frames/s" + (', seasonal' if r['seasonal'] == 'yes' else ''), '']
    for k in ('idea', 'opening', 'timeline', 'camera', 'look', 'text', 'product', 'cuts', 'ending', 'steal', 'weak'):
        o.append(f"- **{k.capitalize()}:** {r[k]}")
open('brand-films.md', 'w', encoding='utf8').write('\n'.join(o) + '\n')
print(len(R), 'films')
