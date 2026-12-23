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
     'Quality is an editorial 1-5 score as an advert reference. Times are in seconds. Product share is an estimate by eye.',
     'Lines marked software come from speech and sound recognition and were not checked by ear; opening words can contain recognition errors.', '',
     '## Study these first (5 out of 5)', '', '| Brand | Length | Avg shot | Idea |', '|---|---|---|---|']
c = lambda s: s.replace('|', '/').replace('\n', ' ')
for r in R:
    if r['quality'] == 5: o.append(f"| [{r['brand']}]({r['url']}) | {r['seconds']} s | {r['avg_shot']} s | {c(r['idea'])} |")
def extra(r):
    v, s, cm, cl = r['voice'], r['sound'], r['camera_measured'], r['colour_measured']
    t = [v['kind']]
    if 'language' in v:
        t += [v['language'], f"first word at {v['starts']} s", f"{v['words']} words", f"voice {round(v.get('voice_share', 0)*100)}% of film"]
        if 'words_per_min' in v: t.append(f"{v['words_per_min']} words a minute")
        t.append(f"recognition {v['confidence']}")
        if 'first_words' in v: t.append(f'opens "{v["first_words"]}"')
    out = ['- **Voice (software):** ' + ', '.join(t)]
    if s:
        t = ['music ' + s['music']]
        if 'music_first_heard' in s: t.append(f"from {s['music_first_heard']} s")
        if 'tempo_guess' in s: t.append(f"about {s['tempo_guess']} bpm")
        if 'key_guess' in s: t.append(s['key_guess'])
        if 'recognised' in s: t.append('sounds: ' + ', '.join(f'{n} {x} s' for n, x in s['recognised']))
        if 'near_silence' in s: t.append('near silence at ' + ', '.join(f'{a}-{b}' for a, b in s['near_silence']) + ' s')
        if 'sudden_hits' in s: t.append('sudden hits at ' + ', '.join(map(str, s['sudden_hits'])) + ' s')
        if 'loudness_lufs' in s: t.append(f"{s['loudness_lufs']} LUFS")
        out.append('- **Sound (software):** ' + '; '.join(t))
    if cm: out.append('- **Camera measured:** ' + ', '.join(f'{k.replace("_", " ")} {round(x*100)}%' for k, x in cm.items()))
    if cl: out.append('- **Colours:** ' + ', '.join(f'{h} {round(x*100)}%' for h, x in cl['palette']) + f"; brightness {round(cl['brightness'])}/255, " + ('warm' if cl['warmth'] > 3 else 'cool' if cl['warmth'] < -3 else 'neutral'))
    return out
g = None
for r in sorted(R, key=lambda r: (B[r['brand']], r['brand'].lower())):
    if B[r['brand']] != g: g = B[r['brand']]; o += ['', f'## {g}']
    o += ['', f"### {r['brand']} ({r['quality']}/5)",
          f"[Film]({r['url']}), posted {r['posted']}, {r['seconds']} s, {r['type']}, {r['shots_measured']} shots measured (avg {r['avg_shot']} s), viewed at {r['frames_per_s_viewed']} frames/s" + (', seasonal' if r['seasonal'] == 'yes' else ''), '']
    for k in ('idea', 'opening', 'timeline', 'camera', 'look', 'text', 'product', 'cuts', 'ending', 'steal', 'weak'):
        o.append(f"- **{k.capitalize()}:** {r[k]}")
    o += extra(r)
open('brand-films.md', 'w', encoding='utf8').write('\n'.join(o) + '\n')
print(len(R), 'films')
