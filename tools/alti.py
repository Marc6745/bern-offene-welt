# swissALTI3D (© swisstopo) für die bekanntesten Berge: 20-km-Kacheln mit 12.5 m
import os,json,urllib.request,time,sys,os,numpy as np,rasterio
from concurrent.futures import ThreadPoolExecutor
R='/home/user/bern-raw/alti/'; K=json.load(open('/home/user/bern-raw/alpen.json')) if os.path.exists('/home/user/bern-raw/alpen.json') else [(6,10),(8,7),(7,10),(6,9),(7,9),(7,7),(8,6),(7,6),(9,6),(9,5),(13,2)]
os.environ.update(GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR',CURL_CA_BUNDLE='/root/.ccr/ca-bundle.crt',GDAL_HTTP_MAX_RETRY='4',GDAL_HTTP_RETRY_DELAY='1',GDAL_HTTP_TIMEOUT='20',GDAL_HTTP_CONNECTTIMEOUT='10',CPL_VSIL_CURL_ALLOWED_EXTENSIONS='.tif',GDAL_INGESTED_BYTES_AT_OPEN='16384')
def ls(i,j):
    from geo import g2ll
    f=f'{R}l_{i}_{j}.json'
    if os.path.exists(f): return json.load(open(f))
    x,z=-120000+i*20000,-104000+j*20000; lon,lat=g2ll(np.array([x,x+20000,x,x+20000.]),np.array([z,z,z+20000,z+20000.])); u=f'https://data.geo.admin.ch/api/stac/v1/collections/ch.swisstopo.swissalti3d/items?bbox={lon.min()},{lat.min()},{lon.max()},{lat.max()}&limit=100'; D={}
    while u:
        for k in range(5):
            try: d=json.load(urllib.request.urlopen(u,timeout=15)); break
            except Exception: time.sleep(2**k)
        for q in d['features']:
            y,c=q['id'].split('_')[1:3]; e,n=map(int,c.split('-')); h=[a['href'] for a in q['assets'].values() if '_2_2056' in a['href'] and a['href'].endswith('.tif')]
            if h and D.get(c,('0',))[0]<y: D[c]=(y,h[0])
        u=next((l['href'] for l in d['links'] if l['rel']=='next'),None)
    json.dump(D,open(f,'w')); return D
def tile(ij):
    i,j=ij; f=f'{R}h_{i}_{j}.npy'
    if os.path.exists(f): return
    x,z=-120000+i*20000,-104000+j*20000; H=np.full((1600,1600),np.nan,np.float32); D=ls(i,j)
    def rd(c):
        e,n=map(int,c.split('-')); a=(e*1000-2600000-x)//1000; b=(1200000-n*1000-1000-z)//1000
        if not(0<=a<20 and 0<=b<20): return
        for k in range(4):
            try:
                with rasterio.open('/vsicurl/'+D[c][1]) as s: v=s.read(1,out_shape=(80,80),resampling=rasterio.enums.Resampling.average,masked=True).filled(np.nan)
                H[b*80:b*80+80,a*80:a*80+80]=v; return
            except Exception as er: time.sleep(1+k)
        print('fehlt',c,er,flush=True)
    t=time.time()
    with ThreadPoolExecutor(8) as ex: list(ex.map(rd,D))
    np.save(f,H); print(ij,len(D),round(time.time()-t),'s',np.nanmax(H),float(np.isnan(H).mean()),flush=True)
if __name__=='__main__': [tile(k) for k in K]
