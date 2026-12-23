"""Builds README.md, the compressed boards and the print page (book.html) from ideas.json, the gate notes below and the measured reference data."""
import json,re,glob,os,subprocess,sys,html
S=sys.argv[1]; A=json.load(open('ideas.json'))
def rows(f,n):
    out={}
    for l in open(f):
        c=[x.strip().replace('**','') for x in l.strip().strip('|').split('|')]
        if len(c)==n and c[0].isdigit(): out[int(c[0])]=c
    return out
sh=rows('../../reels-analysis.md',7); so=rows('../../sound-and-voice.md',8)
# number: (score out of 10 for the storyboard, what must be watched when the film is made)
G={1:(9,"Panels must fold, not morph. Make the unfolding shot first as a short test."),
2:(9.5,"Simple and strong. Keep the last beat long."),3:(9,"Pigeon wings may merge; make the take-off shot first."),
4:(9,"One take: ball must keep its size and light."),5:(9,"The dial needs a real watch photo; the dial moment is finished in the edit."),
6:(9,"Petals to gown is the hard moment; test it first."),7:(8.5,"Ribbon looks slightly like metal in two frames; ask for soft grosgrain."),
8:(9,"Needs a real trunk photo. Drawer edges hide the joins."),9:(9,"Count the stripes in every shot: three."),
10:(9,"Shadow must touch the runner's feet."),11:(9.5,"Played completely straight. Very low risk."),
12:(8.5,"Folding must look like land, not only a printed blanket."),13:(8.5,"Shapes are close, not exact; the curve is lined up in the edit."),
14:(8.5,"Red must look like silk, never like blood."),15:(9.5,"Needs a real Hilux photo."),
16:(9,"Same seat in every shot; use the first frame as the plate."),17:(9,"Children must look alive, not like toys."),
18:(9.5,"Sun keeps one size and place."),19:(9,"Umbrella stays one object while it grows."),
20:(9,"Towers move as solid blocks; cut to the beat."),21:(9,"Dosa keeps one shape in the air."),
22:(9,"Thar grille needs a real photo, or it may look like another car."),23:(9,"Sev must stay thin and crisp close up."),
24:(9,"Hands on the loom are the hard part."),25:(9.5,"Symbols must be exact; check each window shape."),
26:(9,"Invented characters only."),27:(9,"Six short pieces of original music are needed."),
28:(8.5,"The two blue birds do not yet read as two ticks; a second drawing showed three birds and was rejected."),29:(9,"Same cabin in every window shot."),
30:(9.5,"Dragon real and calm, food appetising."),31:(9,"One slow drop is the whole film; test that shot first."),
32:(8.5,"Tiny crowd must look alive; biscuit pattern correct."),33:(9,"Statues stay bronze and stone."),
34:(9.5,"Tornado stays small and playful."),35:(9,"Folding must be clean, like card."),
36:(9.5,"Very safe to make: one locked frame."),37:(8.5,"The change from desert to hand is one hidden join; test it first."),
38:(9.5,"Baby always calm, safe and clothed."),39:(9,"Box keeps the same size and height in every cut."),
40:(9,"Only one red and one yellow umbrella."),41:(8.5,"Car must not look like a toy when it moves."),
42:(9.5,"Dog stays a flat pencil line."),43:(9,"Pasta must be recognised at once in every shot."),
44:(9,"Hero case one colour; wheels turn properly."),45:(9,"Light on the face must follow the sun."),
46:(9.5,"Needs a real Bateel box photo."),47:(9,"Needs a real photo of the building; it stays level."),
48:(9,"Toes and footprints natural."),49:(9,"Needs a real drone photo; string held properly."),
50:(9,"Fog must look like steam, slow and soft.")}
E=html.escape; os.makedirs('boards',exist_ok=True); pages=[]; md=[]; tab=[]
for i,a in enumerate(A,1):
    p=max(glob.glob(f'{S}/s{i:02d}_*.png'),key=os.path.getmtime); b=f'boards/{i:02d}.jpg'
    subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-vf',"scale='min(1100,iw)':-2",'-q:v','5',b],check=True)
    r=int(re.match(r'\d+',a['reference'])[0]); s,m=sh[r],so[r]; sc,w=G[i]
    ref=f"{s[2]}: {s[3]}, {s[4]} shots, average {s[5]}; music {m[2]}; near silence {m[4]}; sudden hits {m[5]}"
    fr=''.join(f"<li>{E((f['t']+' s: ') if f.get('t') else '')}{E(f['pic'])}</li>" for f in a['frames'])
    pages.append(f"""<section><img src="{b}"><div><h2>{i}. {E(a['brand'])}<small>{E(a['title'])} · {a['seconds']} s · {sc}/10</small></h2><p class=i>{E(a['idea'])}</p><ol>{fr}</ol>
<p><b>Your reference:</b> {E(a['reference'])}. Also {E(a['support'])}.</p><p><b>Reference measured:</b> {E(ref)}.</p><p><b>Our cut:</b> {E(a['cuts'])}. <b>Look:</b> {E(a['look'])}.</p><p><b>Product:</b> {E(a['product'])}.</p><p><b>Sound plan:</b> {E(a['sound'])}.</p><p><b>Watch when filming:</b> {E(w)} {E(a['risk'])}.</p></div></section>""")
    tab.append(f"| {i} | {a['brand']} | {a['country']} | {a['idea']} | {s[2]} | {a['seconds']} s | {sc} |")
    md.append(f"## {i}. {a['brand']}: {a['title']}\n\n![]({b})\n\n{a['idea']}\n\n| | Reference | Ours |\n|---|---|---|\n| Film | {a['reference']} | supported by {a['support']} |\n| Length and shots | {s[3]}, {s[4]} shots, average {s[5]} | {a['seconds']} s, {a['cuts']} |\n| Sound | music {m[2]}; silence {m[4]}; hits {m[5]} | {a['sound']} |\n| Colour | {m[7]} | {a['look']} |\n| Product | see `reels-timelines.md` | {a['product']} |\n\n"+'\n'.join(f"- {(f['t']+' s: ') if f.get('t') else ''}{f['pic']}" for f in a['frames'])+f"\n\n**Score {sc}/10. Watch:** {w} {a['risk']}.\n")
head=open('intro.md').read()
open('README.md','w').write(head+'\n| # | Brand | Country | Idea | Main reference | Length | Score |\n|---|---|---|---|---|---|---|\n'+'\n'.join(tab)+'\n\n'+'\n'.join(md))
open(f'{S}/book.html','w').write("""<meta charset=utf8><base href="file://"""+os.getcwd()+"""/"><style>@page{size:1600px 1000px;margin:0}body{margin:0;font:16px/1.38 'DejaVu Sans',Arial}section{width:1600px;height:1000px;box-sizing:border-box;padding:34px;display:flex;gap:36px;page-break-after:always;align-items:center;overflow:hidden}img{max-width:800px;max-height:930px;flex:none}h2{font-size:32px;margin:0 0 8px}small{display:block;font-size:17px;color:#777;font-weight:400}.i{font-size:20px;color:#a33000;margin:8px 0}ol{padding-left:20px;font-size:14px}li{margin:3px 0}p{margin:7px 0;font-size:14px}</style>"""+''.join(pages))
print(len(pages),sum(1 for v in G.values() if v[0]>=9))
