"""Schweiz-Kacheln 20 km: Höhe 50 m, Satellit 20 m + Wasser-Alpha, Strassen, Gebäude."""
import sys,json,numpy as np,shapely,pyarrow.parquet as pq
from PIL import Image; Image.MAX_IMAGE_PIXELS=None
from scipy.ndimage import map_coordinates,uniform_filter,gaussian_filter
from rasterio import features; from rasterio.transform import from_origin
from concurrent.futures import ProcessPoolExecutor,ThreadPoolExecutor
from geo import *; import tiles as TT
RAW='/home/user/bern-raw/'; OUT='/home/user/bern-game/data/ch/'; X0,Z0,NX,NZ=-120000,-104000,18,12; T=20000
def heights():
    f=RAW+'h50.npy'
    if not os.path.exists(f):
        xs=np.arange(X0,X0+NX*T+1,50.); zs=np.arange(Z0,Z0+NZ*T+1,50.); M,ox,oy=TT.mosaic(5.7,45.65,10.75,47.95,12); H=np.zeros((len(zs),len(xs)),np.float32); M=uniform_filter(M,2)
        for r in range(0,len(zs),400):
            Z,X=np.meshgrid(zs[r:r+400],xs,indexing='ij'); lon,lat=g2ll(X,Z); x,y=TT.px(lon,lat,12); H[r:r+400]=map_coordinates(M,[y-oy,x-ox],order=1,mode='nearest')
        np.save(f,H)
    return np.load(f)
def border():
    g=proj(shapely.from_wkb(pq.read_table(RAW+'ch_border.parquet').to_pylist()[0]['geometry'])); return g
def index(B,TI):
    # Flugplätze + Orte + Grenze
    a=pq.read_table(RAW+'ch_air.parquet').to_pylist(); rw=[]; BB=B.simplify(200).buffer(3000)
    for r in a:
        gg=proj(shapely.from_wkb(r['geometry']))
        if r['class'] in('runway','taxiway','airstrip') and gg.geom_type=='LineString' and BB.contains(gg):
            t=dict(r['source_tags'] or []); 
            try: w=float(str(t.get('width','')).split()[0])
            except Exception: w=0
            rw.append(dict(c=r['class'],w=w,s=t.get('surface',''),p=np.round(np.asarray(gg.coords)[:,:2],1).tolist()))
    pl=[]
    for r in pq.read_table(RAW+'ch_places.parquet').to_pylist():
        if r['subtype']=='locality' and r['names']:
            gg=proj(shapely.from_wkb(r['geometry'])); nm=r['names']['primary']; pl.append([nm.split(' / ')[0],round(gg.x),round(gg.y),r['population'] or 0])
    pl.sort(key=lambda p:-p[3]); bd=B.simplify(150); polys=[np.round(np.asarray(p.exterior.coords)[:,:2]).astype(int).tolist() for p in getattr(bd,'geoms',[bd]) if p.area>1e6]
    json.dump(dict(x0=X0,z0=Z0,t=T,nx=NX,nz=NZ,tiles=[f'{i}_{j}' for i,j in TI],air=rw,places=pl,border=polys),open(OUT+'index.json','w'),ensure_ascii=False,separators=(',',':')); print('air',len(rw),'places',len(pl),pl[:5])

if __name__=='__main__' and sys.argv[1:]==['index']:
    B=border(); buf=B.simplify(100).buffer(1500); index(B,[(i,j) for i in range(NX) for j in range(NZ) if os.path.exists(f'{OUT}t_{i}_{j}.bin')]); sys.exit()
if __name__=='__main__':
    H=heights(); print('H',H.shape,H.min(),H.max(),flush=True)
    B=border(); shapely.prepare(B); buf=B.buffer(1500); TI=[(i,j) for i in range(NX) for j in range(NZ) if buf.intersects(shapely.box(X0+i*T,Z0+j*T,X0+(i+1)*T,Z0+(j+1)*T))]; print(len(TI),'Kacheln',flush=True)
    q=lambda a:np.round(a*4).clip(-2000,32000).astype(np.int16)
    save(OUT+'base.bin',{'h':(q(H[::4,::4]),'g')})
    # Wasser 20 m
    wt=pq.read_table(RAW+'ch_water.parquet'); wg=proj(shapely.from_wkb(wt['geometry'].to_numpy(zero_copy_only=False)))
    import rasterio.transform as rt
    WM=features.rasterize([(g,255) for g in wg if g.area>400],out_shape=(12000,18000),transform=rt.Affine(20,0,X0,0,20,Z0),fill=0,dtype=np.uint8)
    S=np.load(RAW+'swiss20.npy',mmap_mode='r')
    def grade(a):
        f=a.astype(np.float32)/255; f=np.clip((f-.015)*1.45,0,None); f=f/(1+f*.32)*1.12; f=f**.86; L=f.mean(-1,keepdims=True); f=L+(f-L)*1.08; return (f.clip(0,1)*255).astype(np.uint8)
    np.save(RAW+'wm.npy',WM)
    sm=Image.fromarray(grade(np.asarray(S[::2,::2]))).resize((4096,2731),Image.LANCZOS); wa=Image.fromarray(WM).resize((4096,2731),Image.BOX)
    al=128+(np.asarray(wa)//2); im=np.dstack([np.asarray(sm),al.astype(np.uint8)]); Image.fromarray(im).save(OUT+'base.webp',quality=80,method=4); print('base ok',flush=True)
    # Strassen
    rt_=pq.read_table(RAW+'ch_roads.parquet'); cl=rt_['class'].to_pylist(); fl=rt_['road_flags'].to_pylist(); sc=rt_['subclass'].to_pylist(); g=proj(shapely.from_wkb(rt_['geometry'].to_numpy(zero_copy_only=False)))
    C={'motorway':0,'trunk':1,'primary':2,'secondary':3,'tertiary':4,'standard_gauge':5}; inside=shapely.intersects(B,g)
    P=[];K=[];BR=[]
    for a,b,c,s,ok in zip(g,fl,cl,sc,inside):
        if not ok or (c=='standard_gauge' and s): continue
        for p,k in pieces(a,b):
            if k==2: continue
            P.append(p);K.append(C[c]+(8 if s=='link' else 0));BR.append(k==1)
    P=[np.asarray(p.simplify(1.5).coords)[:,:2] for p in P]; print('roads',len(P),sum(map(len,P)),flush=True)
    ter=lambda x,z:map_coordinates(H,[(np.asarray(z)-Z0)/50,(np.asarray(x)-X0)/50],order=1,mode='nearest')
    Y=solve_bridges(P,BR,ter,[True]*len(P)); by={}
    for i,p in enumerate(P):
        m=p.mean(0); by.setdefault((int((m[0]-X0)//T),int((m[1]-Z0)//T)),[]).append(i)
    bl=np.load(RAW+'ch_buildings.npy'); bx=bl[:,0]-E0; bz=N0-bl[:,1]; ok=shapely.contains_xy(B,bx,bz); bl,bx,bz=bl[ok],bx[ok],bz[ok]; print('bld',len(bl),flush=True)
    ti=((bx-X0)//T).astype(int); tj=((bz-Z0)//T).astype(int); tk=ti*100+tj; od=np.argsort(tk,kind='stable'); tk=tk[od]
    def tile(ij):
        i,j=ij; x0,z0=X0+i*T,Z0+j*T; n=f'{OUT}t_{i}_{j}'
        h=H[j*400:j*400+401,i*400:i*400+401]; arr={'h':(q(h),'g')}
        I=by.get(ij,[]); 
        if I:
            pts=np.concatenate([P[k] for k in I]); arr['rp']=(np.round((pts-[x0,z0])*2).astype(np.int32),'x'); arr['rn']=(np.array([len(P[k]) for k in I],np.uint16),''); arr['rc']=(np.array([K[k]|(128 if BR[k] else 0) for k in I],np.uint8),'')
            yb=[np.round(Y[k]*4).astype(np.int16) for k in I if BR[k]]; arr['ry']=(np.concatenate(yb) if yb else np.zeros(0,np.int16),'d')
        a,b=np.searchsorted(tk,[i*100+j,i*100+j+1]); o=od[a:b]
        if len(o):
            u=(bx[o]-x0)*2;v=(bz[o]-z0)*2; cell=(v//2000)*20+u//2000; s=np.lexsort((u,cell)); o=o[s];u=u[s];v=v[s]; r=bl[o]; f=np.sqrt(r[:,5].clip(.35,1))
            L,W=r[:,2]*f,r[:,3]*f; ar=L*W; hh=np.where(r[:,6]>2,r[:,6],np.where(r[:,7]>0,r[:,7]*3+1.5,np.where(ar<45,3.2,np.where(ar<260,8.2,np.where(ar<900,11,9.5)))))
            arr['b']=(np.stack([u,v],1).clip(0,39999).astype(np.uint16),'x'); q8=lambda a,m=1:np.round(a*m).clip(1,255).astype(np.uint8)
            arr['bl']=(q8(L,2),'');arr['bw']=(q8(W,2),'');arr['ba']=(np.round((np.pi-r[:,4])%np.pi/np.pi*255).astype(np.uint8),'');arr['bh']=(q8(hh,2),'')
            arr['bc']=(np.bincount(((v//2000)*20+u//2000).astype(int).clip(0,399),minlength=400).astype(np.uint16),'')
        save(n+'.bin',arr)
        s=grade(np.asarray(S[j*1000:j*1000+1000,i*1000:i*1000+1000])); w=WM[j*1000:j*1000+1000,i*1000:i*1000+1000]
        im=Image.fromarray(np.dstack([s,128+w//2]).astype(np.uint8)).resize((1024,1024),Image.BICUBIC); im.save(n+'.webp',quality=78,method=4); return os.path.getsize(n+'.bin'),os.path.getsize(n+'.webp')
    with ThreadPoolExecutor(4) as ex: R=list(ex.map(tile,TI)); print('MB',np.sum(R,0)/1e6,flush=True)
    index(B,TI)
