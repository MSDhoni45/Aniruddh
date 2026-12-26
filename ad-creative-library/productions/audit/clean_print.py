# clean.py KEY : erase nonsense print on a pack, tracked with SIFT + homography; only the listed frame range changes; sound copied
import cv2,numpy as np,sys,subprocess as S,json
cv2.setNumThreads(1)
def C(cell,scale,ox,oy,pts): return [((x*1.174-4-cell*1008)*scale+ox,(y*1.174-4)*scale+oy) for x,y in pts]
J={'f17':dict(ref=0,a=0,b=43,track=[(60,1330),(430,1330),(640,1700),(560,1790),(60,1600)],mode='dark',polys=[
   C(0,.72,0,1180,[(405,410),(566,443),(566,476),(405,442)]),C(0,.72,0,1180,[(396,482),(700,548),(712,592),(388,520)])]),
 'f33':dict(ref=0,a=0,b=48,track=[(130,1330),(800,1150),(980,1300),(330,1560)],mode='light',polys=[C(1,.5,80,1250,[(1252,182),(1405,118),(1432,150),(1420,192),(1290,248)])]),
 'f38':dict(ref=24,a=0,b=29,track=[(180,540),(950,520),(950,1300),(180,1300)],mode='both',polys=[C(2,.96,80,380,p) for p in (
   [(2350,275),(2490,262),(2490,335),(2355,340)],[(2090,672),(2400,655),(2400,690),(2090,704)],[(2098,712),(2312,690),(2312,790),(2098,800)],[(2412,668),(2492,662),(2492,700),(2412,704)])])}
k=sys.argv[1];j=J[k];src=f'../q/out/{k}.mp4';W,H=1080,1920
r=S.Popen(['ffmpeg','-nostdin','-v','error','-i',src,'-frames:v',str(j['b']),'-vf','scale=out_color_matrix=bt709','-pix_fmt','bgr24','-f','rawvideo','-'],stdout=S.PIPE)
fr=[np.frombuffer(r.stdout.read(W*H*3),np.uint8).reshape(H,W,3).copy() for _ in range(j['b'])]
sift=cv2.SIFT_create(5000);R=fr[j['ref']];g=lambda x:cv2.cvtColor(x,cv2.COLOR_BGR2GRAY)
m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.int32(j['track'])],255);k0,d0=sift.detectAndCompute(g(R),m);bf=cv2.BFMatcher();o=[]
for i,f in enumerate(fr):
    k1,d1=sift.detectAndCompute(g(f),None);q=[a for a,b in bf.knnMatch(d0,d1,k=2) if a.distance<.72*b.distance]
    M,inl=cv2.findHomography(np.float32([k0[a.queryIdx].pt for a in q]),np.float32([k1[a.trainIdx].pt for a in q]),cv2.RANSAC,3)
    pm=np.zeros((H,W),np.uint8)
    for p in j['polys']: cv2.fillPoly(pm,[np.int32(cv2.perspectiveTransform(np.float32([p]),M)[0])],255)
    G=g(f);e=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(31,31));dk=cv2.morphologyEx(G,cv2.MORPH_BLACKHAT,e);lt=cv2.morphologyEx(G,cv2.MORPH_TOPHAT,e)
    t=(dk if j['mode']=='dark' else lt if j['mode']=='light' else np.maximum(dk,lt))>(12 if k!='f38' else 7)
    t=cv2.dilate((t&(pm>0)).astype(np.uint8)*255,np.ones((7,7),np.uint8))&pm
    f=cv2.inpaint(f,t,7,cv2.INPAINT_TELEA);s=cv2.GaussianBlur(f,(0,0),5);al=cv2.GaussianBlur(cv2.dilate(t,np.ones((5,5),np.uint8)),(0,0),2)[...,None]/255.
    al=al*(pm[...,None]>0);n=np.random.default_rng(i).normal(0,1.6,(H,W,1));fr[i]=np.clip(f*(1-al)+(s+n)*al,0,255).astype(np.uint8)
    if i%8==0:print(k,i,len(q),int(inl.sum()),flush=True)
h=[fr[int(x)] for x in np.linspace(0,j['b']-1,5)];cv2.imwrite(f'clean/{k}.jpg',np.hstack([cv2.resize(x,(540,960)) for x in h]))

w=S.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','24','-i','-','-i',src,'-filter_complex',f"[0:v]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1[p];[1:v]trim=start_frame={j['b']},setpts=PTS-STARTPTS,format=yuv420p,setsar=1[t];[p][t]concat=n=2:v=1[v]",'-map','[v]','-map','1:a','-c:a','copy','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','fast','-crf','12',f'clean/{k}.tmp.mp4'],stdin=S.PIPE)
for f in fr:w.stdin.write(f.tobytes())
w.stdin.close();w.wait()

import os;os.rename(f'clean/{k}.tmp.mp4',f'clean/{k}.mp4');print('DONE',k)
