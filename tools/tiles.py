"""Mosaikiert Terrarium-Höhenkacheln (AWS Open Data) zu float-Arrays."""
import io,math,os,urllib.request,numpy as np
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
C=os.environ.get('TILE_CACHE','/home/user/bern-raw/tiles'); os.makedirs(C,exist_ok=True)
def tile(z,x,y):
    f=f'{C}/{z}_{x}_{y}.png'
    if not os.path.exists(f):
        for k in range(5):
            try: b=urllib.request.urlopen(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png',timeout=40).read(); break
            except Exception:
                if k==4: raise
        open(f,'wb').write(b)
    a=np.asarray(Image.open(f).convert('RGB')).astype(np.float32)
    return a[...,0]*256+a[...,1]+a[...,2]/256-32768
def px(lon,lat,z):
    n=256*2**z; return (lon+180)/360*n,(1-np.arcsinh(np.tan(np.radians(lat)))/np.pi)/2*n
def mosaic(w,s,e,n,z):
    x0,y0=px(w,n,z); x1,y1=px(e,s,z); X=range(int(x0//256),int(x1//256)+1); Y=range(int(y0//256),int(y1//256)+1)
    M=np.zeros((len(Y)*256,len(X)*256),np.float32)
    def f(t): M[(t[1]-Y[0])*256:(t[1]-Y[0]+1)*256,(t[0]-X[0])*256:(t[0]-X[0]+1)*256]=tile(z,*t)
    with ThreadPoolExecutor(24) as ex: list(ex.map(f,[(x,y) for x in X for y in Y]))
    return M,X[0]*256,Y[0]*256
def sample(w,s,e,n,z,LON,LAT):
    from scipy.ndimage import map_coordinates
    M,ox,oy=mosaic(w,s,e,n,z); x,y=px(LON,LAT,z)
    return map_coordinates(M,[y-oy-.5,x-ox-.5],order=1,mode='nearest')
