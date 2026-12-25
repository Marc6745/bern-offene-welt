# Alpenkacheln mit 25-m-Gelände (statt 50 m): schärfere Gipfel und Grate
import sys,os,re,glob,gzip,json,struct,numpy as np,shapely,pyarrow.parquet as pq
from scipy.ndimage import map_coordinates,gaussian_filter,distance_transform_edt; from concurrent.futures import ProcessPoolExecutor
from geo import *; import tiles as TT
from build_country import border,OUT,RAW,X0,Z0,T
from swissimage import orte
DT={'int16':'<i2','int32':'<i4','uint8':'u1','uint16':'<u2'}
def load(f):
    b=gzip.decompress(open(f,'rb').read()); n=struct.unpack('<I',b[4:8])[0]; h=json.loads(b[8:8+n]); B=b[8+n:]; R=[]
    for a in h['arrays']: s=int(a['t'][1:]); R.append((a,B[a['o']:a['o']+a['l']*s]))
    return h['meta'],R
def dec(R,n):
    for a,r in R:
        if a['n']==n:
            s=int(a['t'][1:]); r=np.frombuffer(r,np.uint8)
            if s==2: k=len(r)//2; r=np.stack([r[:k],r[k:]],1).ravel()
            v=np.frombuffer(r.tobytes(),'<'+a['t']).reshape(a['s']); return np.cumsum(v,0) if a['e'] in 'xd' and a['e'] else v
def store(f,meta,R,H):
    import geo; geo.save(f+'~',{'h':(H,'g')},meta); _,N=load(f+'~'); os.remove(f+'~'); A=[];B=bytearray()
    for a,r in N+[x for x in R if x[0]['n']!='h']:
        while len(B)%4:B.append(0)
        A.append({**a,'o':len(B)}); B+=r
    h=json.dumps(dict(meta=meta,arrays=A),separators=(',',':'),ensure_ascii=False).encode(); h+=b' '*(-(len(h)+8)%4); open(f,'wb').write(gzip.compress(b'BGP1'+struct.pack('<I',len(h))+h+bytes(B),9,mtime=0))
def job(a):
    i,j,H,rects,E=a; x0,z0=X0+i*T,Z0+j*T; P=8; g=np.arange(-P,801+P)*25.; X,Z=np.meshgrid(x0+g,z0+g); lon,lat=g2ll(X,Z)
    h=TT.sample(lon.min()-.01,lat.min()-.01,lon.max()+.01,lat.max()+.01,13,lon,lat); h=h+(h-gaussian_filter(h,1.6))*.35
    A=np.full((1640,1640),np.nan,np.float32)
    for di in(-1,0,1):
        for dj in(-1,0,1):
            f=RAW+f'alti/h_{i+di}_{j+dj}.npy'
            if os.path.exists(f):
                q=np.load(f,mmap_mode='r'); r=lambda e:((slice(0,20),slice(1580,1600)) if e<0 else (slice(20,1620),slice(0,1600)) if e==0 else (slice(1620,1640),slice(0,20))); (c1,s1),(c2,s2)=r(di),r(dj); A[c2,c1]=q[s2,s1]
    m=np.isfinite(A); m[m]=A[m]>50; w=np.clip(distance_transform_edt(m)/16,0,1) if not m.all() else np.ones(A.shape); A=np.where(m,A,0); u=[(Z-z0)/12.5-.5+20,(X-x0)/12.5-.5+20]; aw=map_coordinates(w,u,order=1,mode='nearest'); av=map_coordinates(A,u,order=1,mode='nearest')
    h=np.where(aw>.05,h*(1-aw)+av*aw,h); h,X,Z=(v[P:-P,P:-P] for v in(h,X,Z))
    o=map_coordinates(H,[np.arange(801)[:,None]/2*np.ones((1,801)),np.arange(801)[None,:]/2*np.ones((801,1))],order=1)
    d=np.full(X.shape,1e9)
    for e,q in zip(E,(X-x0,x0+T-X,Z-z0,z0+T-Z)):
        if e: d=np.minimum(d,q)
    for a_,b_,c_,d_ in rects: q=np.hypot(np.maximum(np.maximum(a_-X,X-c_),0),np.maximum(np.maximum(b_-Z,Z-d_),0))-60; d=np.minimum(d,np.maximum(q,0))
    f=f'{OUT}t_{i}_{j}.bin'; S=RAW+f'orig/ch/t_{i}_{j}.bin'
    if not os.path.exists(S): import shutil; shutil.copy(f,S)
    meta,R=load(S); rc=dec(R,'rc')
    if rc is not None and (rc>>7).any():
        rn=dec(R,'rn').astype(int); rp=dec(R,'rp')/2.; m=np.ones(X.shape,bool); c=np.concatenate([[0],np.cumsum(rn)])
        for k in np.flatnonzero(rc>>7):
            p=rp[c[k]:c[k+1]]
            for u,v in zip(p[:-1],p[1:]):
                n=int(np.hypot(*(v-u))//20)+2; q=u+(v-u)*np.linspace(0,1,n)[:,None]; ii=np.round(q/25).astype(int).clip(0,800); m[ii[:,1],ii[:,0]]=False
        d=np.minimum(d,np.maximum(distance_transform_edt(m)*25-40,0))
    k=np.clip(d/250,0,1); k=k*k*(3-2*k); v=o*(1-k)+h*k; store(f,meta,R,np.round(v*4).clip(-2000,32000).astype(np.int16)); return os.path.getsize(f)-os.path.getsize(S)
def main():
    H=np.load(RAW+'h50.npy'); B=border(); C=[]
    for f in glob.glob(OUT+'t_*.bin'):
        i,j=map(int,re.findall(r't_(\d+)_(\d+)',f)[0]); x,z=X0+i*T,Z0+j*T; fr=shapely.box(x,z,x+T,z+T).intersection(B).area/T/T; h=H[j*400:j*400+401,i*400:i*400+401]; gy,gx=np.gradient(h,50.); s=float((np.hypot(gx,gy)>.45).mean()); C.append((s*min(1,fr*2+.15),i,j))
    C.sort(reverse=True); C=[c for c in C if c[0]>.12][:60]; print(len(C),C[-1],flush=True); json.dump([c[1:] for c in C],open(RAW+'alpen.json','w'))
    if len(sys.argv)>1: return
    rc={}; 
    for r in orte(): n=re.sub(r'_\d+_\d+\.jpg$','',r[6]); a=rc.get(n,(1e9,1e9,-1e9,-1e9)); rc[n]=(min(a[0],r[0]),min(a[1],r[1]),max(a[2],r[2]),max(a[3],r[3]))
    F={(i,j) for _,i,j in C}; J=[(i,j,H[j*400:j*400+401,i*400:i*400+401],list(rc.values()),[q not in F for q in((i-1,j),(i+1,j),(i,j-1),(i,j+1))]) for _,i,j in C]
    with ProcessPoolExecutor(4) as ex: print('MB +',sum(ex.map(job,J))/1e6)
if __name__=='__main__': main()
