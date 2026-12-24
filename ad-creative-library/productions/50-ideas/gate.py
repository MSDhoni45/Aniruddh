"""Written gate for each film, and the Muse request built from the same shot list.
python3 gate.py md            -> gates.md
python3 gate.py req 36 25 ... -> prints request JSON (needs ids.json: picture name -> Higgsfield media id)
F(n, seconds, reference line, shots, sound, checks, verdict); a shot is (start, end, picture, action)."""
import json,sys,os
FILMS={}
def F(n,sec,ref,shots,sound,checks,verdict='PASS',take=None): FILMS[n]=dict(take=take,sec=sec,ref=ref,shots=shots,sound=sound,checks=checks,verdict=verdict)
from gates_data import *
A=json.load(open('ideas.json'))
STYLE="Real 35mm film photography, true weight, scale and physics, natural faces and hands, soft film grain. Hard cuts between shots exactly at the times given. Not CGI, not cartoon. No added text, no captions, no watermark."
def prompt(n):
    f=FILMS[n]; used=[]
    for s in f['shots']:
        if s[2] not in used: used.append(s[2])
    if f['take']: L=[f"A {f['sec']} second vertical brand film in ONE unbroken take. {f['take']} The numbered images show the moments along the way; keep people, places and products identical to them."]
    else: L=[f"A {f['sec']} second vertical brand film, {len(f['shots'])} separate shots. The numbered images show how each shot looks; keep people, places and products identical to them."]
    for a,b,p,t in f['shots']: L.append(f"{a:g} to {b:g} s, Image {used.index(p)+1}: {t}")
    return "\n".join(L)+"\n"+(STYLE.replace("Hard cuts between shots exactly at the times given. ","No cuts, no fades. ") if f['take'] else STYLE)+"\n\nSound: "+f['sound']+" No voice, no speech.",used
if sys.argv[1]=='md':
    o=["# Written gates: film against reference, before any video credit","","Rule: `../../instructions.md`. Reference seconds are from `../../reels-timelines.md`. A film is sent to video only with PASS. The result after the video is in `results.md`.",""]
    for n in sorted(FILMS):
        f=FILMS[n]; a=A[n-1]; k=len(f['shots']); o+=[f"## {n}. {a['brand']}, {a['title']}: {f['verdict']}","",f"- **Reference:** {f['ref']}",f"- **Film:** {f['sec']} s, {('one take through '+str(k)+' moments') if f['take'] else str(k)+' shots, '+format(f['sec']/k,'.1f')+' s a shot on average'}, one picture for each",f"- **Sound:** {f['sound']}",f"- **Brand, realism and risks:** {f['checks']}","","| Time | Picture | What happens |","|---|---|---|"]+[f"| {s[0]:g}-{s[1]:g} | {s[2]} | {s[3]} |" for s in f['shots']]+[""]
    open('gates.md','w').write("\n".join(o)); print(len(FILMS))
else:
    ids=json.load(open(os.environ['IDS'])); R=[]
    for n in map(int,sys.argv[2:]):
        assert FILMS[n]['verdict']=='PASS'; assert FILMS[n]['sec']<=25; p,u=prompt(n)
        R.append(dict(index=n,params=dict(model='muse_video_2_0',mode='generate',duration=FILMS[n]['sec'],aspect_ratio='9:16',medias=[dict(role='image_references',value=ids[f'{n:02d}_{x}.jpg']) for x in u],prompt=p)))
    print(json.dumps(dict(requests=R)))
