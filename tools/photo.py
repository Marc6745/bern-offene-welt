# Mischt scharfe swisstopo-Luftbilder mit den gleichmässigen Farben von Sentinel-2. Aufruf: photo.py orte | land
import sys,glob,re,numpy as np,shapely; from PIL import Image; from scipy.ndimage import gaussian_filter,map_coordinates; from concurrent.futures import ProcessPoolExecutor
from swissimage import orte,R; O='/home/user/bern-raw/orig/'; D='/home/user/bern-game/data/'
lin=lambda a:np.asarray(a,np.float32)/255
def mix(sw,ra):
    f=sw*ra; return np.clip(np.where(f>.85,.85+.15*np.tanh((f-.85)/.15),f),0,1)
def rat(t,s,sg,m=None):
    if m is None: m=np.ones(t.shape[:2],np.float32)
    b=lambda a:np.stack([gaussian_filter(a[...,k]*m,sg,mode='nearest') for k in range(3)],-1); w=gaussian_filter(m,sg,mode='nearest')[...,None]+1e-4
    return np.clip((b(t)/w+.02)/(b(s)/w+.02),.35,3)**.55
def ort(n):
    J=[a for a in orte() if a[6].startswith(R+n+'_')]; x0=min(a[0] for a in J);z0=min(a[1] for a in J);W=int(max(a[2] for a in J)-x0)//2;H=int(max(a[3] for a in J)-z0)//2
    I=Image.new('RGB',(W,H)); [I.paste(Image.open(a[6]),(int(a[0]-x0)//2,int(a[1]-z0)//2)) for a in J]
    t=Image.open(O+f'r/{n}.webp').convert('RGB'); k=min(1,4096/max(W,H)); I=I.resize((round(W*k),round(H*k)),Image.LANCZOS)
    ls=(W//10,H//10); r=rat(lin(t.resize(ls,Image.BOX)),lin(I.resize(ls,Image.BOX)),12); r=np.stack([np.asarray(Image.fromarray(r[...,c]).resize(I.size,Image.BICUBIC)) for c in range(3)],-1)
    Image.fromarray((mix(lin(I),r)*255).astype(np.uint8)).save(D+f'r/{n}.webp',quality=74,method=4); return n,I.size
_G=None
def tile(a):
    i,j,ra,ma=a; t=Image.open(O+f'ch/t_{i}_{j}.webp').convert('RGBA'); N=2048; T=np.asarray(t.resize((N,N),Image.BICUBIC)); s=lin(Image.open(f'{R}t_{i}_{j}.jpg').convert('RGB').resize((N,N),Image.LANCZOS))
    p=(np.arange(N)+.5)/N*200-.5+2; Y,X=np.meshgrid(p,p,indexing='ij'); u=lambda a:map_coordinates(a,[Y,X],order=1,mode='nearest').astype(np.float32); r=np.stack([u(ra[...,c]) for c in range(3)],-1)
    m=np.clip(u(ma)*2-1,0,1)[...,None]; f=mix(s,r)*m+lin(T[...,:3])*(1-m); Image.fromarray(np.dstack([(f*255).astype(np.uint8),T[...,3]])).save(D+f'ch/t_{i}_{j}.webp',quality=72,method=4)
if __name__=='__main__':
    if sys.argv[1]=='orte':
        with ProcessPoolExecutor(3) as ex: [print(*x,flush=True) for x in ex.map(ort,['bern','luzern','zermatt','genf','basel','zuerich','interlaken','lausanne','lugano','thun'])]
    else:
        from build_country import border; from rasterio import features; from rasterio.transform import from_origin
        TI=[tuple(map(int,re.findall(r't_(\d+)_(\d+)',f)[0])) for f in glob.glob(O+'ch/t_*.webp')]; A=np.zeros((2400,3600,3),np.float32); S=A.copy(); ok=np.zeros(A.shape[:2],np.float32)
        for i,j in TI:
            q=(slice(j*200,j*200+200),slice(i*200,i*200+200)); A[q]=lin(Image.open(O+f'ch/t_{i}_{j}.webp').convert('RGB').resize((200,200),Image.BOX)); S[q]=lin(Image.open(f'{R}t_{i}_{j}.jpg').convert('RGB').resize((200,200),Image.BOX)); ok[q]=1
        B=border(); m=features.rasterize([(shapely.transform(B,lambda c:np.stack([c[:,0]+120000,-c[:,1]-104000],1)),1)],out_shape=(2400,3600),transform=from_origin(0,0,100,100),fill=0).astype(np.float32)
        r=rat(A,S,5,m*ok); ms=gaussian_filter(m,1.2); r=np.pad(r,((2,2),(2,2),(0,0)),mode='edge'); ms=np.pad(ms,2,mode='edge')
        with ProcessPoolExecutor(3) as ex: list(ex.map(tile,[(i,j,r[j*200:j*200+204,i*200:i*200+204],ms[j*200:j*200+204,i*200:i*200+204]) for i,j in TI]))
        print('land fertig',ms.max(),flush=True)
