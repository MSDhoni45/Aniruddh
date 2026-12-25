import torch,torch.nn as nn,torch.nn.functional as F,numpy as np
class Net(nn.Module):
    def __init__(s,nf=64,nc=32,up=4):
        super().__init__(); b=[nn.Conv2d(3,nf,3,1,1),nn.PReLU(nf)]
        for _ in range(nc): b+=[nn.Conv2d(nf,nf,3,1,1),nn.PReLU(nf)]
        b.append(nn.Conv2d(nf,3*up*up,3,1,1)); s.body=nn.ModuleList(b); s.up=up
    def forward(s,x):
        o=x
        for l in s.body:o=l(o)
        return F.pixel_shuffle(o,s.up)+F.interpolate(x,scale_factor=s.up,mode='nearest')
def load(dn=0.5):
    a=torch.load('m/g.pth',weights_only=True,map_location='cpu')['params'];b=torch.load('m/w.pth',weights_only=True,map_location='cpu')['params']
    n=Net();n.load_state_dict({k:dn*a[k]+(1-dn)*b[k] for k in a});return n.eval().to(memory_format=torch.channels_last)
@torch.inference_mode()
def run(n,f,size=(1920,1080)):  # f HxWx3 uint8 rgb
    x=torch.from_numpy(f.copy()).permute(2,0,1)[None].float().div(255).to(memory_format=torch.channels_last)
    with torch.autocast('cpu',dtype=torch.bfloat16): y=n(x)
    y=F.interpolate(y.float(),size=size,mode='area' if y.shape[-1]%size[1]==0 else 'bicubic',antialias=False if y.shape[-1]%size[1]==0 else True)
    return y[0].clamp(0,1).mul(255).round().byte().permute(1,2,0).numpy()
