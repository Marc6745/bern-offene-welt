import numpy as np,shapely,gzip,json,os,struct
from pyproj import Transformer
E0,N0=2600000,1200000
_t=Transformer.from_crs(4326,2056,always_xy=True); _i=Transformer.from_crs(2056,4326,always_xy=True)
def ll2g(lon,lat): e,n=_t.transform(lon,lat); return np.asarray(e)-E0,N0-np.asarray(n)
def g2ll(x,z): return _i.transform(np.asarray(x)+E0,N0-np.asarray(z))
def proj(g): return shapely.transform(g,lambda c:np.stack(ll2g(c[:,0],c[:,1]),1))
def save(path,arrays,meta={}):
    """Format: 'BGP1' u32 headerlen json | arrays; gzip. Delta-codierte Arrays: enc='d'."""
    H=[];B=bytearray()
    for n,(a,enc) in arrays.items():
        a=np.asarray(a); s=a.shape
        if enc=='d': b=a.reshape(-1).astype(np.int64); a=np.diff(b,prepend=0).astype(a.dtype)       # 1D-Delta (Wrap ok)
        if enc=='g': b=a.astype(np.int64); d=np.diff(b,axis=1,prepend=0); d[1:,0]=np.diff(b[:,0]); 
        if enc=='g':                                                                                    # 2D-Prädiktor
            p=b.copy(); p[:,1:]-=b[:,:-1]; q=p.copy(); q[1:,1:]-=p[:-1,1:]; q[1:,0]=b[1:,0]-b[:-1,0]; a=q.astype(np.int16)
        if enc=='x': b=a.astype(np.int64); a=np.diff(b,axis=0,prepend=0).astype(a.dtype)             # (n,2)-Delta
        while len(B)%4:B.append(0)
        raw=a.tobytes()
        if a.dtype.itemsize==2: r=np.frombuffer(raw,np.uint8); raw=r[0::2].tobytes()+r[1::2].tobytes() # Bytes trennen → komprimiert besser
        H.append(dict(n=n,t=a.dtype.str[1:],o=len(B),l=int(a.size),e=enc,s=list(s))); B+=raw
    h=json.dumps(dict(meta=meta,arrays=H),separators=(',',':'),ensure_ascii=False).encode(); h+=b' '*(-(len(h)+8)%4)
    os.makedirs(os.path.dirname(path),exist_ok=True); open(path,'wb').write(gzip.compress(b'BGP1'+struct.pack('<I',len(h))+h+bytes(B),9,mtime=0))
def solve_bridges(P,isb,terr,anchor):
    """P: Liste (n,2)-Linien; isb: Brücke?; terr(x,z)->Höhe. Interpoliert Brückenhöhen harmonisch zwischen den Widerlagern."""
    import scipy.sparse as sp,scipy.sparse.linalg as sl
    key=lambda p:(round(float(p[0])*4),round(float(p[1])*4)); fix=set()
    for p,b,a in zip(P,isb,anchor):
        if not b and a: fix.add(key(p[0]));fix.add(key(p[-1])); [fix.add(key(q)) for q in p[1:-1]]
    nid={};pos=[];ed=[];out=[None]*len(P)
    def gid(q):
        k=key(q)
        if k not in nid: nid[k]=len(pos);pos.append((q[0],q[1],k in fix))
        return nid[k]
    for i,(p,b) in enumerate(zip(P,isb)):
        if b:
            g=[gid(q) for q in p]; out[i]=g
            for a,c in zip(g[:-1],g[1:]):
                if a!=c: ed.append((a,c,1/max(.5,np.hypot(pos[a][0]-pos[c][0],pos[a][1]-pos[c][1]))))
    if not pos: return out
    pos=np.array(pos,float); n=len(pos); T=terr(pos[:,0],pos[:,1]); E=np.array(ed); a=E[:,0].astype(int);c=E[:,1].astype(int);w=E[:,2]
    deg=np.bincount(np.r_[a,c],minlength=n); f=(pos[:,2]>0)
    # Komponenten ohne zwei Widerlager: Endpunkte festhalten
    from scipy.sparse.csgraph import connected_components
    A=sp.coo_matrix((np.r_[w,w],(np.r_[a,c],np.r_[c,a])),shape=(n,n)).tocsr(); _,cc=connected_components(A); cnt=np.bincount(cc,weights=f); f|=(deg<=1)&(cnt[cc]<2); cnt=np.bincount(cc,weights=f); f|=cnt[cc]<1
    L=sp.diags(np.asarray(A.sum(1)).ravel())-A; H=T.copy(); u=~f
    if u.any(): H[u]=sl.spsolve(L[u][:,u].tocsc(),-(L[u][:,f]@T[f]))
    return [None if g is None else H[g] for g in out]
def cut(line,t0,t1):
    from shapely.ops import substring
    return substring(line,t0,t1,normalized=True)
def pieces(geom,flags):
    """Teilt ein Segment in (Linie,art): 0 Boden,1 Brücke,2 Tunnel"""
    iv=[]
    for f in flags or []:
        v=f['values'] or []; b=f.get('between') or [0,1]
        if 'is_tunnel' in v or 'is_covered' in v and False: iv.append((b[0],b[1],2))
        elif 'is_bridge' in v: iv.append((b[0],b[1],1))
    if not iv: return [(geom,0)]
    cu=sorted({0,1,*[x for i in iv for x in i[:2]]}); out=[]
    for a,b in zip(cu[:-1],cu[1:]):
        if b-a<1e-6: continue
        k=max([i[2] for i in iv if i[0]<=a+1e-9 and i[1]>=b-1e-9],default=0); g=cut(geom,a,b)
        if g.geom_type=='LineString' and g.length>.2: out.append((g,k))
    return out
