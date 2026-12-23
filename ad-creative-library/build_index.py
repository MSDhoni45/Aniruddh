"""Sort all brand films by the things we choose between when planning an ad. Writes brand-films-index.md."""
import json
R = [json.loads(l) for l in open('brand-films.jsonl', encoding='utf8')]
R.sort(key=lambda r: (-r['quality'], r['brand'].lower()))
o = ['# Brand films, sorted', '', 'Built by `build_index.py`. Each film appears once per section, best score first; the number is our 1-5 score.',
     'Look a brand up in `brand-films.md` for the full notes. Labels from sound and speech software can be wrong.']
def sec(title, key, order=None):
    g = {}
    for r in R:
        for k in key(r): g.setdefault(k, []).append(f"{r['brand']} {r['quality']}")
    o.extend(['', f'## {title}'])
    for k in (order or sorted(g, key=lambda k: -len(g[k]))):
        if k in g: o.extend(['', f'**{k} ({len(g[k])}):** ' + ', '.join(g[k])])
S = lambda r: r['sound'] or {}
sec('By type', lambda r: [r['type']])
sec('By length', lambda r: ['10 s or less' if r['seconds'] <= 10 else '11-20 s' if r['seconds'] <= 20 else '21-35 s' if r['seconds'] <= 35 else '36-60 s' if r['seconds'] <= 60 else 'Over 60 s'],
    ['10 s or less', '11-20 s', '21-35 s', '36-60 s', 'Over 60 s'])
sec('By voice', lambda r: [r['voice']['kind']])
sec('By language spoken (other than English)', lambda r: [r['voice']['language']] if r['voice'].get('language', 'English') != 'English' else [])
sec('By music', lambda r: [S(r).get('music', 'no sound file')])
sec('By sound trick', lambda r: (['Near silence before the end'] if S(r).get('near_silence') else []) + (['Sudden loud hit'] if S(r).get('sudden_hits') else []))
sec('By pace', lambda r: [] if not r['avg_shot'] else ['Fast, under 1.2 s a shot' if r['avg_shot'] < 1.2 else 'Medium, 1.2-3 s' if r['avg_shot'] < 3 else 'Slow, 3 s or more'],
    ['Fast, under 1.2 s a shot', 'Medium, 1.2-3 s', 'Slow, 3 s or more'])
def col(r):
    c = r['colour_measured']
    return [] if not c else [('Dark' if c['brightness'] < 70 else 'Bright' if c['brightness'] > 150 else 'Mid') + (', warm' if c['warmth'] > 3 else ', cool' if c['warmth'] < -3 else ', neutral')]
sec('By light and colour', col)
sec('Season', lambda r: ['Holiday or seasonal' if r['seasonal'] == 'yes' else 'Any time of year'])
open('brand-films-index.md', 'w', encoding='utf8').write('\n'.join(o) + '\n')
