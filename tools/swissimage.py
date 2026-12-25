# Holt SWISSIMAGE (© swisstopo, frei nutzbar mit Quellenangabe) als Bodenbilder. Aufruf: swissimage.py laden_land | laden_orte
import sys,os,io,time,json,urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
R='/home/user/bern-raw/si/'; os.makedirs(R,exist_ok=True); E0,N0=2600000,1200000
def get(x0,z0,x1,z1,w,h,f):
    if os.path.exists(f): return
    u=f'https://wms.geo.admin.ch/?SERVICE=WMS&REQUEST=GetMap&VERSION=1.3.0&LAYERS=ch.swisstopo.swissimage&STYLES=&CRS=EPSG:2056&BBOX={E0+x0},{N0-z1},{E0+x1},{N0-z0}&WIDTH={w}&HEIGHT={h}&FORMAT=image/jpeg'
    for k in range(5):
        try:
            b=urllib.request.urlopen(u,timeout=120).read(); Image.open(io.BytesIO(b)).load(); open(f+'~','wb').write(b); os.rename(f+'~',f); return
        except Exception as e: time.sleep(2**k); err=e
    print('FEHLT',f,err,flush=True)
def land():
    import glob,re; J=[]
    for f in glob.glob('/home/user/bern-game/data/ch/t_*.bin'):
        i,j=map(int,re.findall(r't_(\d+)_(\d+)',f)[0]); x,z=-120000+i*20000,-104000+j*20000; J.append((x,z,x+20000,z+20000,2000,2000,f'{R}t_{i}_{j}.jpg'))
    return J
def orte():
    G={'bern':(-3584,-3584,19,19),'luzern':(64000,-13312,7,8),'zermatt':(23040,101888,4,6),'genf':(-101888,79872,9,8),'basel':(9216,-69632,8,9),'zuerich':(80896,-49664,9,10),'interlaken':(30720,28160,7,6),'lausanne':(-64000,45568,8,8),'lugano':(115712,101888,6,8),'thun':(12800,20480,7,6)}
    return [(x+i*512,z+j*512,x+i*512+min(4,nx-i)*512,z+j*512+min(4,nz-j)*512,min(4,nx-i)*256,min(4,nz-j)*256,f'{R}{n}_{i}_{j}.jpg') for n,(x,z,nx,nz) in G.items() for i in range(0,nx,4) for j in range(0,nz,4)]
if __name__=='__main__':
    J=land() if sys.argv[1]=='laden_land' else orte(); t=time.time()
    with ThreadPoolExecutor(5) as ex: list(ex.map(lambda a:get(*a),J))
    print('fertig',len(J),round(time.time()-t),'s',flush=True)
