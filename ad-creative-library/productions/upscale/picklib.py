import subprocess as S,json,os,glob,numpy as np
from concurrent.futures import ThreadPoolExecutor
def info(f):
    r=S.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height,nb_frames,color_space','-of','json',f],capture_output=True,text=True).stdout
    s=json.loads(r)['streams'][0];return s['width'],int(s['nb_frames']),s.get('color_space','unknown')
def g(f): 
    r=S.run(['ffmpeg','-v','error','-threads','1','-i',f,'-vf',r"select=not(mod(n\,24)),scale=90:160,format=gray",'-fps_mode','vfr','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(r,np.uint8).astype(float)
def one(k):
    s=f'src/{k}.mp4';w,n,c=info(s);b=None;m=g(s)
    C=[f'../fifty/vid/ed/{k[1:]}.mp4',f'../fifty/vid/{k[1:]}.mp4'] if k[0]=='f' and k[1:].isdigit() else [f'../ny/t/{k}-cut.mp4',f'../ny/t/{k}.mp4']+glob.glob(f'../ny/t/{k[:3]}fix.mp4')
    for f in C:
        if not os.path.exists(f):continue
        W,N,cs=info(f)
        if W==720 and N==n:
            a=g(f)
            if len(a)==len(m):
                D=np.abs(a-m).reshape(-1,160,90);d=D.mean((1,2)).max();B=D.reshape(-1,16,10,9,10).mean((2,4)).reshape(-1,144);loc=(B.max(1)-np.median(B,1)).max()
                print(k,f,'mean',round(d,2),'local',round(loc,1),flush=True)
                if d<1.5 and loc<8 and(b is None or d<b[1]):b=(f,round(d,2),cs)
    return k,(b or (s,0,c)),n
