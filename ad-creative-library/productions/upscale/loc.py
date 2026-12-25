# finds small areas that differ between the old final and another version (things added late, such as a logo)
import subprocess,sys,json,numpy as np
k,new=sys.argv[1],sys.argv[2]; t=json.load(open('trim.json')).get(k,0) if len(sys.argv)<4 else float(sys.argv[3])
W,H=270,480
def rd(f,ss):
    r=subprocess.run(['ffmpeg','-v','error','-threads','1','-ss',str(ss),'-i',f,'-vf',f'fps=4,scale={W}:{H}:flags=area,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(r,np.uint8).reshape(-1,H,W).astype(np.float32)
a,b=rd('src/%s.mp4'%k,t),rd(new,0); n=min(len(a),len(b)); out=[]
for i in range(n):
    d=np.abs((a[i]-a[i].mean())-(b[i]-b[i].mean()))
    g=d[:H//10*10,:W//10*10].reshape(H//10,10,W//10,10).mean((1,3)); m=np.median(g); y,x=np.unravel_index(g.argmax(),g.shape)
    out.append((round(float(g.max()-m),1),i/4,int(x)*40,int(y)*40))
out.sort(reverse=True); print(k,'frames',len(a),len(b),'worst (diff,sec,x,y):',out[:5])
