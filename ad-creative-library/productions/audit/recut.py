#!/usr/bin/env python3
# recut3.py KEY 'json' [gain] : segments {"s","e","crop":[x,y,w],"mirror","rev","x"(no snapping),"f":other picture file,"a":start of main sound}
# Each piece is its own input; sound is cut in numpy with 0.1 s crossfades. Fails if the length is wrong.
import sys,json,subprocess as S,re,os,numpy as np
k=sys.argv[1];seg=json.loads(sys.argv[2]);gain=float(sys.argv[3]) if len(sys.argv)>3 else 0
src=f'clean/{k}.mp4' if os.path.exists(f'clean/{k}.mp4') else f'../q/out/{k}.mp4';os.makedirs('cuts',exist_ok=True);cf=f'cuts/{k}.json'
def out(*a): return S.run(a,capture_output=True,text=True)
if not os.path.exists(cf):
    r=out('ffmpeg','-nostdin','-hide_banner','-threads','1','-i',src,'-vf',"scale=180:-2,select='gt(scene,0.2)',showinfo",'-an','-f','null','-').stderr
    json.dump([round(float(x)*24) for x in re.findall(r'pts_time:([\d.]+)',r)],open(cf,'w'))
cuts=json.load(open(cf));fr=lambda f:int(out('ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',f).stdout.strip().strip(','))
nf=fr(src);R=48000
A=np.frombuffer(S.run(['ffmpeg','-nostdin','-v','error','-i',src,'-vn','-ac','2','-ar',str(R),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2)
def sn(t):
    f=round(t*24);c=[a for a in cuts+[0,nf] if abs(a-f)<=5];return min(c,key=lambda a:abs(a-f)) if c else f
I=[];F=[];TH=[];tot=0;D=R//10
aud=np.zeros((int(60*R),2),np.float32)
for i,s in enumerate(seg):
    x='f' in s or s.get('x');a,b=(round(s['s']*24),round(s['e']*24)) if x else (sn(s['s']),sn(s['e']))
    f=s.get('f',src);b=min(b,fr(f));d=b-a;I+=['-ss',f'{max(0,a/24-0.01):.4f}','-i',f]
    v=f'[{i}:v]trim=end_frame={d},setpts=PTS-STARTPTS'
    if 'crop' in s: X,y,w=s['crop'];v+=f',crop={w}:{w*16//9//2*2}:{X}:{y},scale=1080:1920:flags=lanczos,unsharp=5:5:0.4'
    if s.get('rev'): v+=',reverse,setpts=PTS-STARTPTS'
    if s.get('mirror'): v+=',hflip'
    F.append(v+f',fps=24,setsar=1,format=yuv420p[v{i}]')
    t0=int(s.get('a',a/24)*R);n=round(d/24*R);p=round(tot/24*R);cont=i and abs(t0-pe)<R*0.15
    if cont:t0=pe   # sound simply runs on: no crossfade
    pre=D if i and not cont else 0;pe=t0+n
    c=A[max(0,t0-pre):t0+n];pad=n+pre-len(c);c=np.pad(c,((pre-(t0-max(0,t0-pre)),0),(0,0))) if t0<pre else c;c=np.pad(c,((0,max(0,n+pre-len(c))),(0,0)))[:n+pre].copy()
    q=np.linspace(0,1,D)[:,None]
    if pre: c[:D]*=np.sin(q*np.pi/2);aud[p-D:p]*=np.cos(q*np.pi/2)
    aud[p-pre:p+n]+=c
    if 'f' not in s: TH.append((a,b,tot))
    print(f"  {k} {a/24:.2f}-{b/24:.2f}",{q:s[q] for q in s if q not in'sex'} or '');tot+=d
T=tot/24;aud=aud[:round(T*R)]*10**(gain/20);w=int(.35*R);aud[-w:]*=np.linspace(1,0,w)[:,None];aud.tofile(f'new/{k}.f32')
P='/home/user/Aniruddh/ad-creative-library/productions/'
E=[(x.get('key') or 'f%02d'%int(x['no']),x) for p in ('50-ideas','2026-12-new-year') for x in (lambda d:d if isinstance(d,list) else d['posts'])(json.load(open(P+p+'/posts.json')))]
th=dict(E)[k]['thumbnailOffset'];ft=(th or 0)*24/1000;nt=[round((t+ft-a)/24*1000) for a,b,t in TH if a<=ft<b]
json.dump({'thumb_old':th,'thumb':nt[0] if nt else None,'dur':T},open(f'new/{k}.json','w'))
n=len(seg);F.append(''.join(f'[v{i}]' for i in range(n))+f'concat=n={n}:v=1[v];[{n}:a]alimiter=limit=0.79:level=0,aresample=48000[a]')
o=f'new/{k}.mp4'
S.run(['ffmpeg','-nostdin','-v','error','-y']+I+['-f','f32le','-ar',str(R),'-ac','2','-i',f'new/{k}.f32','-filter_complex',';'.join(F),'-map','[v]','-map','[a]']+open('enc.txt').read().replace('medium','fast').split()+[o],check=True);os.remove(f'new/{k}.f32')
assert fr(o)==tot,(k,'wrong length',fr(o),tot)
r=out('ffmpeg','-nostdin','-hide_banner','-i',o,'-vn','-af','silencedetect=n=-45dB:d=0.3,ebur128=peak=true','-f','null','-').stderr
S.run(['ffmpeg','-nostdin','-v','error','-y','-i',o,'-vf','fps=2,scale=150:-2,tile=12x4','-frames:v','1',f'new/{k}.jpg'])
print('thumb',th,'->',nt[0] if nt else 'LOST','|',k,f'{T:.2f}s',re.findall(r'I: +(-[\d.]+) LUFS',r)[-1],re.findall(r'Peak: +(-?[\d.]+)',r)[-1],re.findall(r'silence_\w+: [\d.]+',r))
