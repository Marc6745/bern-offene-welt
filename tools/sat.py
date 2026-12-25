"""Sentinel-2 (Copernicus) Echtfarben-Mosaik. sat.py swiss | sat.py <region>"""
import json,sys,os,numpy as np,rasterio
from rasterio.vrt import WarpedVRT
from rasterio.enums import Resampling
from rasterio.transform import from_bounds
from concurrent.futures import ThreadPoolExecutor
os.environ.update(GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR',CPL_VSIL_CURL_ALLOWED_EXTENSIONS='.tif',GDAL_HTTP_MAX_RETRY='4',GDAL_CACHEMAX='512',CURL_CA_BUNDLE='/root/.ccr/ca-bundle.crt')
H=os.path.dirname(os.path.abspath(__file__)); RAW='/home/user/bern-raw'
U='https://sentinel-cogs.s3.us-west-2.amazonaws.com/'
M=json.load(open(f'{RAW}/scenes.json'))
def pick(t):
    # grüne, wolkenfreie Szene möglichst nahe am 8. August 2025
    import datetime as D
    def sc(m):
        d=m[2].split('_')[2]; day=abs((D.date(2025,int(d[4:6]),int(d[6:]))-D.date(2025,8,8)).days)
        return m[3]*8+m[4]+m[5]*.5+day*.05+(0 if d[:4]=='2025' else 4)
    return min([m for m in M if m[0]==t and m[4]<3],key=sc)
def read(t,b,w,h):
    m=pick(t)
    with rasterio.open(U+m[1]+'TCI.tif') as d:
        with WarpedVRT(d,crs='EPSG:4326',transform=from_bounds(*b,w,h),width=w,height=h,resampling=Resampling.bilinear,nodata=0) as v:
            return v.read().astype(np.uint8)
def mos(tiles,b,w,h):
    with ThreadPoolExecutor(6) as ex: A=list(ex.map(lambda t:read(t,b,w,h),tiles))
    return A
if __name__=='__main__':
    from PIL import Image
    if sys.argv[1]=='swiss':
        # LV95, 20 m/Pixel, 360 x 240 km
        W,Hh=18000,12000; T=[t for t in sorted({m[0] for m in M}) if t!='31TGH']
        cv=np.lib.format.open_memmap(f'{RAW}/swiss20.npy','w+',np.uint8,(Hh,W,3))
        def one(t):
            m=pick(t)
            with rasterio.open(U+m[1]+'TCI.tif') as d:
                with WarpedVRT(d,crs='EPSG:2056',transform=from_bounds(2480000,1064000,2840000,1304000,W,Hh),width=W,height=Hh,resampling=Resampling.bilinear,nodata=0) as v:
                    from rasterio.warp import transform_bounds
                    l,bt,r,tp=transform_bounds(d.crs,'EPSG:2056',*d.bounds)
                    c0,c1=[int(np.clip((x-2480000)/20,0,W)) for x in(l,r)]; r0,r1=[int(np.clip((1304000-y)/20,0,Hh)) for y in(tp,bt)]
                    if c1<=c0 or r1<=r0: return
                    a=v.read(window=((r0,r1),(c0,c1))).transpose(1,2,0)
            o=cv[r0:r1,c0:c1]; k=(o.sum(2)==0)&(a.min(2)>0); o[k]=a[k]; print(t,m[2],k.mean().round(2),flush=True)
        with ThreadPoolExecutor(4) as ex: list(ex.map(one,sorted(T,key=lambda t:t not in('32TLT','32TMT','32TLS','32TMS'))))
    else:
        R=json.load(open(H+'/regions.json'))
        for n in sys.argv[1:]:
            b=R[n]['bbox']; import math
            w=int((b[2]-b[0])*111320*math.cos(math.radians(b[1]))/5); h=int((b[3]-b[1])*111320/5)
            c=R[n]['center']; T='31TGM' if n in('genf','lausanne') else {'zuerich':'32TMT','luzern':'32TMT','lugano':'32TMR','zermatt':'32TLS' }.get(n,'32TLT')
            if n=='thun': T='32TLS'
            if n=='interlaken': T='32TMS'
            a=mos([T],b,w,h)[0]; print(n,T,w,h,(a.sum(0)==0).mean())
            Image.fromarray(a.transpose(1,2,0)).save(f'{RAW}/{n}_sat.png')
