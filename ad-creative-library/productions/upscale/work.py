# AI upscale: 1080 master -> 720 (area) -> 4x net -> 1080, 80% net + 20% lanczos, tagged bt709, sound copied
import sys,subprocess as S,numpy as np,torch,os,time,json
from concurrent.futures import ThreadPoolExecutor
from up import *
torch.set_num_threads(4); n=load(0.6)
from picklib import one
TR=json.load(open('trim.json'))
W,H=720,1280
def film(k):
    s=f'src/{k}.mp4';o=f'out/{k}.mp4'
    if os.path.exists(o):return
    _,(alt,df,cs),fr=one(k);print(k,'from',alt,'diff',df,cs,fr,flush=True);ss=str(TR.get(k,0))
    m='bt709' if cs=='bt709' else 'bt601'
    r=S.Popen(['ffmpeg','-v','error','-ss',ss,'-i',alt,'-vf',f'scale={W}:{H}:flags=area:in_color_matrix={m}','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=S.PIPE)
    w=S.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','24','-i','-','-ss',ss,'-i',s,'-map','0:v','-map','1:a','-shortest','-vf','noise=alls=2:allf=t,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','medium','-crf','16','-maxrate','25M','-bufsize','37M','-threads','2',*(['-af','afade=t=in:d=0.06','-c:a','aac','-b:a','256k'] if ss!='0' else ['-c:a','copy']),'-movflags','+faststart',f'out/{k}.part.mp4'],stdin=S.PIPE)
    c=0;t=time.time()
    while True:
        b=r.stdout.read(W*H*3)
        if len(b)<W*H*3:break
        a=np.frombuffer(b,np.uint8).reshape(H,W,3)
        u=run(n,a).astype(np.float32)
        x=torch.from_numpy(a.copy()).permute(2,0,1)[None].float()
        l=F.interpolate(x,size=(1920,1080),mode='bicubic',antialias=False)[0].permute(1,2,0).numpy()
        w.stdin.write(np.clip(u*.8+l*.2+.5,0,255).astype(np.uint8).tobytes());c+=1
        if c%60==0:print(k,c,round(time.time()-t),flush=True)
    w.stdin.close();w.wait();r.wait()
    if w.returncode==0 and r.returncode==0:os.rename(f'out/{k}.part.mp4',o);print('DONE',k,c,round(time.time()-t),flush=True)
    else:print('FAIL',k,flush=True)
for l in open('order'):
    k=l.split()[0]
    if os.path.exists('hold/'+k):continue
    try:film(k)
    except Exception as e:print('ERR',k,e,flush=True)
