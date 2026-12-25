"""Detailgebiet (Stadt): Gelände 8 m, Gebäudegrundrisse, Strassen/Wege, Flächen, Bäume, Objekte."""
import sys,json,re,numpy as np,shapely,pyarrow.parquet as pq,rasterio.transform as rt
from PIL import Image
from scipy.ndimage import map_coordinates,gaussian_filter,distance_transform_edt,minimum_filter,binary_dilation
from rasterio import features
from geo import *; import tiles as TT
RAW='/home/user/bern-raw/'; OUT='/home/user/bern-game/data/r/'; C=512; G=8
REG=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/regions.json'))
RC=dict(motorway=0,trunk=1,primary=2,secondary=3,tertiary=4,unclassified=5,residential=5,living_street=6,service=7,pedestrian=8,track=9,cycleway=10,footway=11,path=12,bridleway=12,steps=13,unknown=7,standard_gauge=14,narrow_gauge=14,tram=15,light_rail=15,funicular=14)
WD=[11,9,8.5,7.5,7,6,5,3.6,6,2.8,2.5,2,1.5,2,3,3]
AC=dict(grass=1,park=2,garden=2,forest=3,wood=3,meadow=4,farmland=5,pitch=6,playground=7,plaza=8,pedestrian=8,parking=9,cemetery=2,allotments=10,orchard=4,railway=11,construction=7,track=12,scrub=13,shrub=13,flowerbed=14,grassland=1,recreation_ground=1,village_green=1,golf_course=1,wetland=13,sand=7,beach=7,shingle=7,stadium=8,industrial=15,commercial=15,retail=15,plant_nursery=10,farmyard=15,platform=16)
def col(c):
    if not c: return -1
    m=re.match(r'#?([0-9a-fA-F]{6})$',c.strip()); N=dict(red=0xa0402f,brown=0x7a4a35,grey=0x808080,gray=0x808080,white=0xeeeae0,black=0x303030,yellow=0xe0c888,beige=0xd9cba8,green=0x7a8a6a,blue=0x7088a8,orange=0xc98050)
    return int(m[1],16) if m else N.get(c.lower(),-1)
def build(name):
    r=REG[name]; w,s,e,n=r['bbox']; x,z=ll2g(np.array([w,e,w,e]),np.array([s,s,n,n]))
    x0=int(np.ceil(max(x[0],x[2])/C)*C);x1=int(np.floor(min(x[1],x[3])/C)*C);z0=int(np.ceil(max(z[2],z[3])/C)*C);z1=int(np.floor(min(z[0],z[1])/C)*C)
    nx,nz=(x1-x0)//C,(z1-z0)//C; box=shapely.box(x0,z0,x1,z1); W,Hh=nx*64+1,nz*64+1
    rd=lambda t:(lambda tb:(tb,proj(shapely.from_wkb(tb['geometry'].to_numpy(zero_copy_only=False)))))(pq.read_table(f'{RAW}{name}_{t}.parquet'))
    X,Z=np.meshgrid(x0+np.arange(W)*G,z0+np.arange(Hh)*G); lon,lat=g2ll(X,Z); H=TT.sample(w-.01,s-.01,e+.01,n+.01,14,lon,lat).astype(float)
    H=gaussian_filter(H,1.1); aff=rt.Affine(G,0,x0-G/2,0,G,z0-G/2)
    # --- Wasser
    wt,wg=rd('water'); wc=wt['class'].to_pylist(); big=[g for g,c in zip(wg,wc) if g.geom_type in('Polygon','MultiPolygon') and (g.area>250) and c not in('swimming_pool','water_storage')]
    m=features.rasterize([(g,1) for g in big],out_shape=(Hh,W),transform=aff,fill=0,all_touched=False).astype(bool) if big else np.zeros((Hh,W),bool)
    lev=np.full((Hh,W),-32768.)
    if m.any():
        mn=minimum_filter(H,9); a=np.where(m,mn,0); wgt=gaussian_filter(m.astype(float),5); L=gaussian_filter(a,5)/np.maximum(wgt,1e-6); L2=np.where(m,np.minimum(L,mn+.8),0); L=gaussian_filter(L2,3)/np.maximum(gaussian_filter(m.astype(float),3),1e-9)
        di=distance_transform_edt(m)*G; do=distance_transform_edt(~m); idx=distance_transform_edt(~m,return_distances=False,return_indices=True); LN=L[idx[0],idx[1]]
        H=np.where(m,L-np.clip(.6+di*.09,0,3.5),np.where(do<4,np.maximum(H,LN+np.where(do<2,.7,.9)),H)); H=np.where((do>0)&(do<4),np.minimum(H,LN+1.6+(do-1)*5.5),H); lev=np.where(do<=2,LN,-32768.)
    # --- Flugplatz einebnen
    it,ig=rd('infrastructure'); ic=it['class'].to_pylist(); isb=it['subtype'].to_pylist()
    rwy=[(g,c) for g,c in zip(ig,ic) if c in('runway','taxiway') and g.geom_type=='LineString']
    if rwy:
        rm=features.rasterize([(g.buffer(45),1) for g,c in rwy],out_shape=(Hh,W),transform=aff,fill=0).astype(bool); k=gaussian_filter(rm.astype(float),2); S=gaussian_filter(H,18); H=H*(1-k)+S*k
    HC=np.load(RAW+'h50.npy',mmap_mode='r'); hc=map_coordinates(np.asarray(HC[int((z0+104000)//50)-2:int((z1+104000)//50)+4,int((x0+120000)//50)-2:int((x1+120000)//50)+4]),[(Z-z0)/50+((z0+104000)/50-int((z0+104000)//50)+2),(X-x0)/50+((x0+120000)/50-int((x0+120000)//50)+2)],order=1,mode='nearest')
    ed=np.minimum.reduce([np.arange(W)[None,:]*np.ones((Hh,1)),(W-1-np.arange(W))[None,:]*np.ones((Hh,1)),np.arange(Hh)[:,None]*np.ones((1,W)),(Hh-1-np.arange(Hh))[:,None]*np.ones((1,W))]); kb=np.clip(ed/22,0,1); kb=kb*kb*(3-2*kb); H=H*kb+hc*(1-kb); lev=np.where((lev>-9999)&(ed<3),-32768.,lev)
    t0,g0=rd('segment'); SX=[];SW=[];SH=[]
    ht=lambda x,z:map_coordinates(H,[(z-z0)/G,(x-x0)/G],order=1,mode='nearest')
    from scipy.ndimage import uniform_filter1d
    for a,c,sb,f in zip(g0,*[t0[k].to_pylist() for k in('class','subtype','road_flags')]):
        k=RC.get(c); 
        if sb!='road' or k is None or k>7 or a.geom_type!='LineString' or not a.intersects(box): continue
        for ln,art in pieces(a,f):
            if art or ln.length<6: continue
            q=shapely.get_coordinates(shapely.line_interpolate_point(ln,np.arange(0,ln.length+2.9,3.))); y=ht(q[:,0],q[:,1]); y=uniform_filter1d(y,min(9,len(y)),mode='nearest') if len(y)>3 else y
            SX.append(q);SH.append(y);SW.append(np.full(len(q),WD[k]/2+(2 if k<7 else .5)))
    if SX:
        from scipy.spatial import cKDTree
        SX=np.concatenate(SX);SH=np.concatenate(SH);SW=np.concatenate(SW); d,i=cKDTree(SX).query(np.stack([X.ravel(),Z.ravel()],1),k=4,distance_upper_bound=16)
        ok=np.isfinite(d); i=np.where(ok,i,0); wq=np.where(ok,1/(d+.5)**2,0); y=(SH[i]*wq).sum(1)/np.maximum(wq.sum(1),1e-9); eb=np.where(ok[:,0],d[:,0]-SW[i[:,0]],99); k=np.clip(1-(eb-4.5)/5.,0,1); k=(k*k*(3-2*k)).reshape(H.shape); k=np.where(m,0,k)*kb
        H=H*(1-k)+y.reshape(H.shape)*k
    ter=lambda x,z:map_coordinates(H,[(np.asarray(z)-z0)/G,(np.asarray(x)-x0)/G],order=1,mode='nearest')
    # --- Strassen
    t,g=rd('segment'); P=[];K=[];BR=[];NM=[];names=[''];ni={'':0}; ANC=[];LV=[]
    for a,c,sb,sc,f,nm,lr in zip(g,*[t[k].to_pylist() for k in('class','subtype','subclass','road_flags','names','level_rules')]):
        if sb=='water' or (c is None) or a.geom_type!='LineString' or not a.intersects(box): continue
        if c in('standard_gauge','narrow_gauge','tram') and sc and False: continue
        k=RC.get(c,7)
        if sb=='rail': k=15 if c in('tram','light_rail') else 14
        q=(nm or {}).get('primary') or ''
        if q not in ni: ni[q]=len(names);names.append(q)
        rf=list(f or [])
        # Schienenbrücken: Overture liefert für rail keine road_flags → Level nutzen
        if sb=='rail': rf+= [dict(values=['is_bridge' if l['value']>0 else 'is_tunnel'],between=l.get('between')) for l in (lr or []) if l['value']!=0]
        if k==11 and sc in('sidewalk','crosswalk'): k=16 if sc=='sidewalk' else 17
        for p,b in pieces(a,rf):
            if b==2: continue
            P.append(np.asarray(p.simplify(.25).coords)[:,:2]);K.append(k);BR.append(b==1);NM.append(ni[q]);ANC.append(k not in(13,))
    Y=solve_bridges(P,BR,ter,ANC)
    # Damm: Gelände an Strassenbrücken nicht über Fahrbahn
    # --- Gebäude
    t,g=rd('building'); cols=[t[k].to_pylist() for k in('height','num_floors','min_height','subtype','class','names','roof_shape','roof_height','facade_color','roof_color','is_underground','has_parts')]
    cx,cz=ll2g(*r['center']); BV=[];BN=[];BA=[];nm_b=[]; LM=[]
    old=shapely.Polygon(np.stack(ll2g(np.array([7.4400,7.4432,7.4500,7.4590,7.4612,7.4600,7.4500,7.4400]),np.array([46.9470,46.9500,46.9497,46.9500,46.9490,46.9474,46.9460,46.9460])),1)) if name=='bern' else shapely.Point(0,0).buffer(.1)
    RS=dict(flat=0,gabled=1,hipped=2,half_hipped=2,mansard=3,pyramidal=4,skillion=0,dome=4,onion=4,round=1,gambrel=3)
    parts_done=0
    for a,h,fl,mh,sb,c,nm,rs,rh,fc,rcl,ug,hp in zip(g,*cols):
        if ug or a.is_empty: continue
        q=(nm or {}).get('primary') or ''
        for poly in getattr(a,'geoms',[a]):
            if poly.geom_type!='Polygon' or poly.area<6 : continue
            ce=poly.representative_point()
            if not box.contains(ce): continue
            ar=poly.area; d=np.hypot(ce.x-cx,ce.y-cz); O=old.contains(ce); hs=(int(ce.x*7.3)*73856093^int(ce.y*7.3)*19349663)&0xffff
            if name=='bern' and q in('Bundeshaus – Parlamentsgebäude','Münster','Heiliggeistkirche','Zytglogge') : LM.append(dict(n=q,p=np.round(np.asarray(poly.exterior.coords)[:,:2],1).tolist())); continue
            rural=d>(2500 if name in('bern','zuerich') else 1200)
            if c in('garage','garages','shed','carport','roof','hut','kiosk','greenhouse') or ar<38: st=6
            elif c in('church','cathedral','chapel') or sb=='religious' and ar>150: st=7
            elif O or c=='castle': st=0
            elif c in('industrial','warehouse','hangar','factory') or sb=='industrial' or ar>2600: st=5
            elif c in('office','commercial','retail','hospital','university','hotel') or (sb in('commercial','medical') and ar>300): st=4
            elif ar<230 and rural: st=2
            elif ar<170: st=2
            elif rural and ar>330: st=3
            else: st=1 if hs%100<72 else 3
            H0={0:15.5,1:14.5,2:6.2,3:13,4:15,5:9,6:2.6,7:10}[st]*(.88+.24*(hs%17)/17)
            hh=H0
            if h and (h>3.2 or st==6) and not(O and h<11): hh=h
            elif fl: hh=fl*3.05+.6
            rsf={0:1,1:2 if hs%3 else 3,2:1,3:0,4:0,5:0,6:0,7:1}[st]
            if name=='zermatt' and st in(1,3): rsf=1
            if rs in RS: rsf=RS[rs]
            if hh>26 and rs is None: rsf=0
            if ar>1800 and rs is None and not O: rsf=0
            po=poly.simplify(.22); 
            if po.geom_type!='Polygon' or not po.is_valid: po=poly
            po=shapely.geometry.polygon.orient(po,1); rings=[po.exterior]+[i for i in po.interiors if shapely.Polygon(i).area>12]
            V=[np.asarray(i.coords)[:-1,:2] for i in rings]; ev=np.concatenate(V); yy=ter(ev[:,0],ev[:,1])
            BV.append(ev);BN.append([len(v) for v in V]); BA.append([round(yy.min()*10),round(yy.max()*10),round(hh*10),round((mh or 0)*10),st,rsf,round((rh or 0)*10),col(fc),col(rcl),hs])
            if q and ar>200: nm_b.append([q,round(ce.x),round(ce.y)])
    # --- Flächen
    AR=[]; 
    for th in('land_use','land','infrastructure'):
        t2,g2=(it,ig) if th=='infrastructure' else rd(th)
        for a,c,sb in zip(g2,t2['class'].to_pylist(),t2['subtype'].to_pylist()):
            if a.geom_type not in('Polygon','MultiPolygon') or a.area<12 : continue
            k=AC.get(c); 
            if k is None: continue
            for p in getattr(a,'geoms',[a]):
                p=p.simplify(.6); 
                if p.geom_type=='Polygon' and p.intersects(box): AR.append((k,p))
    for p,c in zip(wg,wc):
        if p.geom_type in('Polygon','MultiPolygon'):
            for q in getattr(p,'geoms',[p]): AR.append((20 if c!='swimming_pool' else 21,q.simplify(.4)))
    pr={3:9,20:50,21:51,15:0,11:1,5:2,4:3,1:20,2:4}; AR.sort(key=lambda a:(pr.get(a[0],30),-a[1].area))
    fo=[p for k,p in AR if k==3]
    lt,lg=rd('land'); lc=lt['class'].to_pylist(); TR=[(a.x,a.y) for a,c in zip(lg,lc) if c=='tree' and a.geom_type=='Point' and box.contains(a)]
    for a,c in zip(lg,lc):
        if c=='tree_row' and a.geom_type=='LineString': TR+=[(q.x,q.y) for q in (a.interpolate(d) for d in np.arange(0,a.length,9)) if box.contains(q)]
    # Objekte
    OB=dict(street_lamp=0,bench=1,traffic_signals=2,fountain=3,bus_stop=4,tram_stop=4,fire_hydrant=5,waste_basket=6,post_box=7,crossing=8); O=[(OB[c],a.x,a.y) for a,c in zip(ig,ic) if c in OB and a.geom_type=='Point' and box.contains(a)]
    d2=lambda P:np.round(np.asarray(P).reshape(-1,2)*10-[x0*10,z0*10]).astype(np.int32)
    rings=[];rn=[];ak=[]
    for k,p in AR:
        for ii,rg in enumerate([p.exterior,*p.interiors]): c_=np.asarray(rg.coords)[:,:2]; rings.append(c_);rn.append(len(c_));ak.append(k|(128 if ii else 0))
    yb=[np.round(Y[i]*10).astype(np.int16) for i in range(len(P)) if BR[i]]
    A=np.array(BA,dtype=np.int64)
    arr=dict(h=(np.round(H*20-400*20).clip(-32000,32000).astype(np.int16),'g'),w=(np.where(lev>-9999,np.round(lev*20-8000),-32768).astype(np.int16),'g'),
      rp=(d2(np.concatenate(P)),'x'),rn=(np.array([len(p) for p in P],np.uint16),''),rc=(np.array([k|(128 if b else 0) for k,b in zip(K,BR)],np.uint8),''),rm=(np.array(NM,np.uint16),''),ry=(np.concatenate(yb) if yb else np.zeros(0,np.int16),'d'),
      bv=(d2(np.concatenate(BV)),'x'),br=(np.array([len(b) for b in BN],np.uint8),''),bn=(np.array([k for b in BN for k in b],np.uint16),''),
      ap=(d2(np.concatenate(rings)),'x'),an=(np.array(rn,np.uint16),''),ak=(np.array(ak,np.uint8),''),tp=(d2(sorted(TR,key=lambda t:(t[0]//64,t[1])) if TR else np.zeros((0,2))),'x'),ok=(np.array([o[0] for o in O],np.uint8),''),op=(d2([o[1:] for o in O]),'x'))
    for i,nme in enumerate(['b0','b1','bh','bm','bs','bf','bk','bc','bd','bx']):
        arr[nme]=(A[:,i].astype(np.int32 if nme in('bc','bd') else np.uint16 if nme=='bx' else np.uint8 if nme in('bs','bf') else np.int16),'')
    run=[dict(c=c,p=np.round(np.asarray(g_.coords)[:,:2],1).tolist()) for g_,c in rwy]
    save(OUT+name+'.bin',arr,dict(name=r['name'],x0=x0,z0=z0,nx=nx,nz=nz,cx=round(float(cx)),cz=round(float(cz)),names=names,runways=run,lm=LM,bn=nm_b))
    # Satellit 5 m → Region-Raster
    S=np.asarray(Image.open(f'{RAW}{name}_sat.png')).astype(np.float32); sw,sh=nx*C//4,nz*C//4; X,Z=np.meshgrid(x0+(np.arange(sw)+.5)*4,z0+(np.arange(sh)+.5)*4); lon,lat=g2ll(X,Z)
    px=(lon-w)/(e-w)*S.shape[1]-.5; py=(n-lat)/(n-s)*S.shape[0]-.5; im=np.stack([map_coordinates(S[...,k],[py,px],order=1,mode='nearest') for k in range(3)],-1)
    f=im/255; f=np.clip((f-.015)*1.45,0,None); f=f/(1+f*.32)*1.12; f=f**.86; L=f.mean(-1,keepdims=True); f=L+(f-L)*1.08; Image.fromarray((f.clip(0,1)*255).astype(np.uint8)).save(OUT+name+'.webp',quality=80,method=4)
    print(name,(x0,z0,nx,nz),'geb',len(BV),'str',len(P),'brücken',sum(BR),'fl',len(AR),'bäume',len(TR),'obj',len(O),'lm',[l['n'] for l in LM],round(os.path.getsize(OUT+name+'.bin')/1e6,2),'MB',flush=True)
if __name__=='__main__': build(sys.argv[1])
