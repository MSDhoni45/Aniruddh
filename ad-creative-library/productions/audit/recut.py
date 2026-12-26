#!/usr/bin/env python3
# recut.py KEY 'json' : segments {"s":start,"e":end,"crop":[x,y,w],"mirror":1,"sp":speed}; times snap to real cuts within 0.22 s unless "x":1
import sys,json,subprocess,re,os
k=sys.argv[1];seg=json.loads(sys.argv[2]);gain=float(sys.argv[3]) if len(sys.argv)>3 else 0
src=f'../q/out/{k}.mp4'
if not os.path.exists(src): sys.exit('no '+src)
cf=f'cuts/{k}.json';os.makedirs('cuts',exist_ok=True)
if not os.path.exists(cf):
    r=subprocess.run(['ffmpeg','-nostdin','-hide_banner','-threads','1','-i',src,'-vf',"scale=180:-2,select='gt(scene,0.2)',showinfo",'-an','-f','null','-'],capture_output=True,text=True).stderr
    json.dump([round(float(x)*24) for x in re.findall(r'pts_time:([\d.]+)',r)],open(cf,'w'))
cuts=json.load(open(cf))
nf=int(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',src],capture_output=True,text=True).stdout)
def sn(t,x):
    f=round(t*24)
    if x: return f
    c=[a for a in cuts+[0,nf] if abs(a-f)<=5]
    return min(c,key=lambda a:abs(a-f)) if c else f
F=[];n=len(seg);D=0.1;ov=[]
F.append(f'[0:v]split={n}'+''.join(f'[a{i}]' for i in range(n)));F.append(f'[0:a]asplit={n}'+''.join(f'[b{i}]' for i in range(n)))
tot=0;TH=[]
for i,s in enumerate(seg):
    a=sn(s['s'],s.get('x'));b=min(sn(s['e'],s.get('x')),nf);sp=s.get('sp',1);v=f'[a{i}]trim=start_frame={a}:end_frame={b},setpts=(PTS-STARTPTS)/{sp}'
    if 'crop' in s: x,y,w=s['crop'];v+=f',crop={w}:{w*16//9//2*2}:{x}:{y},scale=1080:1920:flags=lanczos,unsharp=5:5:0.4'
    if s.get('rev'): v+=',reverse'
    if s.get('mirror'): v+=',hflip'
    F.append(v+f',fps=24,setsar=1,format=yuv420p[v{i}]')
    d=round((b-a)/sp);TH.append((a,b,tot,sp));tot+=d;L=d/24
    t0=a/24-(D if i else 0); t1=t0+L*sp+(D if i else 0)
    if t0<0: t1-=t0;t0=0
    F.append(f'[b{i}]atrim={t0:.4f}:{t1:.4f},asetpts=PTS-STARTPTS'+(f',atempo={min(sp,2)}'+(f',atempo={sp/2}' if sp>2 else '') if sp!=1 else '')+f',aresample=48000,apad=whole_dur={L+(D if i else 0):.4f}[c{i}]')
    print(f"  {a/24:.2f}-{b/24:.2f}",{q:s[q] for q in s if q not in'sex'} or '')
F.append(''.join(f'[v{i}]' for i in range(n))+f'concat=n={n}:v=1[v]')
p='[c0]'
for i in range(1,n): F.append(f'{p}[c{i}]acrossfade=d={D}[d{i}]');p=f'[d{i}]'
T=tot/24;F.append(f'{p}volume={gain}dB,alimiter=limit=0.86:level=0,afade=t=out:st={T-0.35:.3f}:d=0.35[a]')
o=f'new/{k}.mp4';os.makedirs('new',exist_ok=True)
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',src,'-filter_complex',';'.join(F),'-map','[v]','-map','[a]','-shortest']+open('enc.txt').read().replace('medium','fast').split()+[o],check=True)
r=subprocess.run(['ffmpeg','-nostdin','-hide_banner','-i',o,'-vn','-af','silencedetect=n=-45dB:d=0.3,ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',o,'-vf','fps=2,scale=150:-2,tile=12x4','-frames:v','1',f'new/{k}.jpg'])
P='/home/user/Aniruddh/ad-creative-library/productions/'
X=[(x.get('key') or 'f%02d'%int(x['no']),x) for p in ('50-ideas','2026-12-new-year') for x in (lambda d:d if isinstance(d,list) else d['posts'])(json.load(open(P+p+'/posts.json')))]
th=dict(X)[k]['thumbnailOffset'];ft=(th or 0)*24/1000
nt=[round((t+(ft-a)/sp)/24*1000) for a,b,t,sp in TH if a<=ft<b]
json.dump({'thumb_old':th,'thumb':nt[0] if nt else None,'dur':T},open(f'new/{k}.json','w'))
print('thumb',th,'->',nt[0] if nt else 'LOST',end=' | ')
print(k,f'{T:.2f}s',re.findall(r'I: +(-[\d.]+) LUFS',r)[-1],re.findall(r'Peak: +(-?[\d.]+)',r)[-1],re.findall(r'silence_\w+: [\d.]+',r))
