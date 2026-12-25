"""Baut Spielfiguren (GLB, geskinnt, 1 Atlas-Textur) aus den CC0-MakeHuman-Daten (npm: ara3d-data)."""
import gzip,json,struct,io,sys,os,colorsys,numpy as np
from PIL import Image
A=sys.argv[1]+'/'; OUT=sys.argv[2]+'/'; os.makedirs(OUT,exist_ok=True)
def pack(f):
    b=gzip.open(A+f).read(); n=struct.unpack('<I',b[4:8])[0]; h=json.loads(b[8:8+n]); o=(8+n+3)//4*4 if False else 8+n
    T=dict(Uint32Array='<u4',Float32Array='<f4',Uint8Array='u1',Uint16Array='<u2')
    return h['meta'],{a['name']:np.frombuffer(b,T[a['type']],a['length'],o+a['offset']) for a in h['arrays']}
cat=json.load(open(A+'catalog.json')); bm,ba=pack('base.pack'); tm,ta=pack('targets.pack')
BASE=ba['positions'].reshape(-1,3); BN=[b['name'] for b in bm['bones']]; PAR={b['name']:b['parent'] for b in bm['bones']}
W=np.zeros((len(BASE),len(BN)),np.float32)
for v in range(len(BASE)):
    s=slice(ba['wOff'][v],ba['wOff'][v+1]); np.add.at(W[v],ba['wBone'][s],ba['wVal'][s])
K=['root','spine04','spine02','neck01','head']+[x+s for s in('.L','.R') for x in('clavicle','upperarm01','lowerarm01','wrist','finger3-1','finger3-2','upperleg01','lowerleg01','foot','toe1-1')]
def keep(n):
    import re
    s=n[-2:] if n[-2:] in('.L','.R') else ''
    m=re.match(r'finger([2-5])-(\d)',n)
    if m: return ('finger3-1' if m[2]=='1' else 'finger3-2')+s
    if n.startswith('toe'): return 'toe1-1'+s
    if n.startswith('shoulder01'): return 'clavicle'+s
    while n and n not in K: n=PAR[n]
    return n or 'root'
MAP=np.array([K.index(keep(n)) for n in BN]); KW=np.zeros((len(BASE),len(K)),np.float32)
for i,k in enumerate(MAP): KW[:,k]+=W[:,i]
KP={'root':None}
for k in K[1:]:
    p=PAR[k]; KP[k]=keep(p) if p else 'root'
KP['finger3-1.L']='wrist.L';KP['finger3-1.R']='wrist.R';KP['finger3-2.L']='finger3-1.L';KP['finger3-2.R']='finger3-1.R'
for s in('.L','.R'): KP['toe1-1'+s]='foot'+s; KP['upperarm01'+s]='clavicle'+s; KP['clavicle'+s]='spine02'
KP['neck01']='spine02'
def target(P,n,w=1):
    if w==0:return
    o,l,s=tm['targets'][n]; sl=slice(o,o+l); d=lambda c:np.cumsum(ta[c+'lo'][sl].astype(np.uint16)|(ta[c+'hi'][sl].astype(np.uint16)<<8),dtype=np.uint16).astype(np.int16)*s
    i=np.cumsum(ta['idx'][sl].astype(np.int64))
    if len(i)==0: return
    np.add.at(P,i.astype(int),np.stack([d('x'),d('y'),d('z')],1)*w)
def entry(kind,i): return next(x for x in cat[kind] if x['id']==i)
def tint(im,col):
    c=np.array([int(col[k:k+2],16) for k in(1,3,5)],float)/255; a=np.asarray(im.convert('RGBA')).astype(float); L=a[...,:3].mean(2,keepdims=True)/255
    m=np.median(L[a[...,3]>20]) or 1; a[...,:3]=(np.clip(L/m,0,1.7)*c).clip(0,1)*255; return Image.fromarray(a.astype('uint8'))
def tex(mat,key='diffuse'): return Image.open(A+'textures/'+(mat.get(key) or mat['diffuse']))
def build(o):
    P=BASE.copy(); g=o['g']; age=o.get('age','young'); m=o.get('muscle','averagemuscle'); wt=o.get('weight','averageweight')
    target(P,f'macrodetails/caucasian-{g}-{age}'); target(P,f'macrodetails/universal-{g}-{age}-{m}-{wt}')
    if o.get('h'): target(P,f"macrodetails/height/{g}-{age}-{m}-{wt}-{'max' if o['h']>0 else 'min'}height",abs(o['h']))
    pr=f'macrodetails/proportions/{g}-{age}-{m}-{wt}-idealproportions'
    if pr in tm['targets']: target(P,pr,.7)
    for n,w in o.get('t',{}).items():
        if n in tm['targets']: target(P,n,w)
        else: print('?',n)
    S=o.get('size',512); AT=Image.new('RGBA',(S*2,S*2),(0,0,0,0)); parts=[]; dele=np.zeros(len(P),bool)
    outf=entry('outfits',o['outfit']); pf,_=pack(outf['file']); 
    def proxy(file,img,rect,isbody=False):
        me,a=pack(file); r=a['refs'].reshape(-1,3); w=a['weights'].reshape(-1,3); of=a['offsets'].reshape(-1,3)
        sc=np.array([abs(P[s[0]][k]-P[s[1]][k])/s[2] if s else 1 for k,s in enumerate(me['scale'])])
        V=(P[r]*w[...,None]).sum(1)+of*sc; vw=(KW[r]*np.abs(w)[...,None]).sum(1)
        fv=a['faceVerts'].reshape(-1,4); fu=a['faceUVs'].reshape(-1,4); uv=a['uvs'].reshape(-1,2); fs=a['faceSizes']
        if isbody: vd=dele[r].all(1)|(dele[r].sum(1)>=2); ok=~vd[fv].all(1); fv,fu,fs=fv[ok],fu[ok],fs[ok]
        else: dele[a['deleteVerts']]=True
        x,y,q=rect; im=img.convert('RGBA').resize((int(S*q),int(S*q)),Image.LANCZOS); AT.paste(im,(int(x*S),int(y*S)))
        u=np.clip(uv%1.0001,.004,.996); U=np.stack([(x+u[:,0]*q)/2,(y+(1-u[:,1])*q)/2],1)
        tri=[];
        for f,t,s in zip(fv,fu,fs):
            tri.append([(f[0],t[0]),(f[1],t[1]),(f[2],t[2])])
            if s==4: tri.append([(f[0],t[0]),(f[2],t[2]),(f[3],t[3])])
        T=np.array(tri)  # n,3,2
        # Normalen pro Position (glatt)
        q3=V[T[...,0]]; n=np.cross(q3[:,1]-q3[:,0],q3[:,2]-q3[:,0]); N=np.zeros_like(V)
        for k in range(3): np.add.at(N,T[:,k,0],n)
        N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
        fl=T.reshape(-1,2); un,inv=np.unique(fl,axis=0,return_inverse=True)
        parts.append((V[un[:,0]],N[un[:,0]],U[un[:,1]],vw[un[:,0]],inv.reshape(-1)))
    ot=tex(outf['material'],o.get('okey','diffuse'))
    if o.get('ocol'): ot=tint(ot,o['ocol'])
    proxy(outf['file'],ot.convert('RGB'),(1,0,1))
    if o.get('shoes'):
        sh=entry('shoes',o['shoes']); proxy(sh['file'],tex(sh['material']).convert('RGB'),(1,1,.5))
    if o.get('hat'):
        sh=entry('hats',o['hat']); im=tex(sh['material']); proxy(sh['file'],(tint(im,o['hatcol']) if o.get('hatcol') else im).convert('RGB'),(1.5,1.5,.5))
    if o.get('hair'):
        h=entry('hair',o['hair']); im=tex(h['material'],'dye' if o.get('hcol') else 'diffuse'); proxy(h['file'],tint(im,o['hcol']) if o.get('hcol') else im,(0,1,1))
    e=entry('eyes',o.get('eyes','brown')); proxy('proxies/eyes_low-poly.pack',Image.open(A+'textures/'+e['material']['diffuse']).convert('RGB'),(1.5,1,.5))
    b=entry('eyebrows',o.get('brow','eyebrow001')); proxy(b['file'],tex(b['material']),(1,1.5,.5))
    sk=entry('skins',o['skin']); proxy(('proxies/body_male_generic.pack' if g=='male' else 'proxies/body_female_generic.pack') if S>512 else ('proxies/body_male1591.pack' if g=='male' else 'proxies/body_female1605.pack'),tex(sk['material']).convert('RGB'),(0,0,1),True)
    # zusammenführen
    n0=0; I=[]
    for p in parts: I.append(p[4]+n0); n0+=len(p[0])
    V,N,U,WW=[np.concatenate([p[k] for p in parts]) for k in range(4)]; I=np.concatenate(I)
    y0=V[:,1].min(); V=(V-[0,y0,0])*.1
    J=bm['joints']; hd={k:(P[J[next(b for b in bm['bones'] if b['name']==k)['head']]].mean(0)-[0,y0,0])*.1 for k in K}
    hd['root']=(P[J['pelvis.L____head']].mean(0)*0+(P[J['root____head']].mean(0)-[0,y0,0])*.1)
    ix=np.argsort(-WW,1)[:,:4]; wv=np.take_along_axis(WW,ix,1); wv/=wv.sum(1,keepdims=True)+1e-9
    buf=bytearray(); bv=[]; acc=[]
    def add(a,ct,ty,tgt=None,mm=False):
        while len(buf)%4: buf.append(0)
        d=dict(buffer=0,byteOffset=len(buf),byteLength=a.nbytes); 
        if tgt:d['target']=tgt
        bv.append(d); buf.extend(a.tobytes()); c=dict(bufferView=len(bv)-1,componentType=ct,count=len(a) if a.ndim>1 else a.size,type=ty)
        if ty=='MAT4': c['count']=len(a)
        if mm: c['min']=a.min(0).tolist();c['max']=a.max(0).tolist()
        if ct in(5121,5123) and ty=='VEC4' and mm is None: c['normalized']=True
        acc.append(c); return len(acc)-1
    w8=np.round(wv*255).astype(np.uint8); w8[:,0]+=(255-w8.sum(1,dtype=int)).astype(np.uint8)
    at=dict(POSITION=add(V.astype('<f4'),5126,'VEC3',34962,True),NORMAL=add(N.astype('<f4'),5126,'VEC3',34962),TEXCOORD_0=add(U.astype('<f4'),5126,'VEC2',34962),JOINTS_0=add(ix.astype(np.uint8),5121,'VEC4',34962),WEIGHTS_0=add(w8,5121,'VEC4',34962,None))
    ii=add(I.astype('<u2') if len(V)<65536 else I.astype('<u4'),5123 if len(V)<65536 else 5125,'SCALAR',34963)
    ib=np.tile(np.eye(4,dtype='<f4'),(len(K),1,1))
    for k,b in enumerate(K): ib[k,3,:3]=-hd[b]
    ia=add(ib,5126,'MAT4')
    bio=io.BytesIO(); a=np.array(AT); a[...,:3][a[...,3]==0]=a[int(S*1.2):,:S,:3][a[int(S*1.2):,:S,3]>99].mean(0) if o.get('hair') else 0
    Image.fromarray(a).save(bio,'WEBP',quality=82,alpha_quality=80,exact=True)
    im=np.frombuffer(bio.getvalue(),np.uint8); add(im,5121,'SCALAR'); acc.pop(); 
    nodes=[dict(name='body',mesh=0,skin=0)]+[dict(name=k.replace('.','_'),translation=(hd[k]-(hd[KP[k]] if KP[k] else 0)).tolist()) for k in K]
    for k,b in enumerate(K):
        ch=[K.index(c)+1 for c in K if KP[c]==b]
        if ch: nodes[k+1]['children']=ch
    G=dict(asset=dict(version='2.0',generator='bern-game',copyright='CC0 MakeHuman'),scene=0,scenes=[dict(nodes=[0,1])],nodes=nodes,meshes=[dict(primitives=[dict(attributes=at,indices=ii,material=0)])],
      skins=[dict(joints=list(range(1,len(K)+1)),inverseBindMatrices=ia,skeleton=1)],materials=[dict(pbrMetallicRoughness=dict(baseColorTexture=dict(index=0),metallicFactor=0,roughnessFactor=.8),alphaMode='MASK',alphaCutoff=.4,doubleSided=True)],
      textures=[dict(extensions=dict(EXT_texture_webp=dict(source=0)))],images=[dict(mimeType='image/webp',bufferView=len(bv)-1)],extensionsUsed=['EXT_texture_webp'],accessors=acc,bufferViews=bv,buffers=[dict(byteLength=len(buf))])
    while len(buf)%4: buf.append(0)
    G['buffers'][0]['byteLength']=len(buf); j=json.dumps(G,separators=(',',':')).encode(); j+=b' '*(-len(j)%4)
    open(OUT+o['id']+'.glb','wb').write(b'glTF'+struct.pack('<II',2,12+8+len(j)+8+len(buf))+struct.pack('<I',len(j))+b'JSON'+j+struct.pack('<I',len(buf))+b'BIN\0'+buf)
    print(o['id'],len(V),'v',len(I)//3,'t',round(V[:,1].max(),2),'m',len(buf)//1024,'KB')
C=[dict(id='player',g='male',skin='young_caucasian_male2',outfit='male_casualsuit01',shoes='shoes05',hair='short02',eyes='blue',muscle='averagemuscle',h=.02,size=1024),
 dict(id='heldin',g='female',skin='young_caucasian_female2',outfit='toigo_female_double-breasted_suit',shoes='shoes05',hair='ponytail01',eyes='green',h=.05,size=1024),
 dict(id='polizei',g='male',skin='young_caucasian_male',outfit='male_casualsuit05',ocol='#1d2b4a',shoes='shoes02',hair='short04',muscle='maxmuscle',h=.05,size=512),
 dict(id='m1',g='male',skin='middleage_caucasian_male',outfit='male_worksuit01',ocol='#5a6048',okey='solid',shoes='shoes05',hair='short01',h=.1),
 dict(id='m2',g='male',skin='young_african_male',outfit='male_casualsuit05',shoes='shoes05',hair='afro01',h=.04),
 dict(id='m3',g='male',skin='old_caucasian_male',age='old',outfit='male_casualsuit03',shoes='shoes02',hair='short03',hcol='#b8b6b0',weight='maxweight'),
 dict(id='m4',g='male',skin='young_asian_male',outfit='male_casualsuit06',shoes='shoes05',hair='short04',h=-.1),
 dict(id='m5',g='male',skin='middleage_caucasian_male',outfit='toigo_male_double-breasted_suit',shoes='shoes02',hair='short02',hcol='#4a3322',h=-.05),
 dict(id='w1',g='female',skin='young_caucasian_female',outfit='female_elegantsuit01',shoes='shoes05',hair='bob01',h=0),
 dict(id='w2',g='female',skin='young_african_female',outfit='toigo_halter_dress_midi',shoes='shoes05',hair='braid01',h=.05),
 dict(id='w3',g='female',skin='old_caucasian_female',age='old',outfit='female_elegantsuit01',ocol=None,shoes='shoes02',hair='bob02',hcol='#cfccc6'),
 dict(id='w4',g='female',skin='young_asian_female',outfit='toigo_female_suit',shoes='shoes02',hair='long01',h=.1),
 dict(id='w5',g='female',skin='middleage_caucasian_female',outfit='toigo_dress_with_tiered_skirt',shoes='shoes02',hair='toigo_blunt_bob',h=.1)]
if __name__=='__main__':
    only=sys.argv[3:]
    for o in C:
        if not only or o['id'] in only: build(o)
