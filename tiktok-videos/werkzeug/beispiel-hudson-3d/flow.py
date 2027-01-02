# 3D-Schluesselbilder -> 30 fps per optischem Fluss; schreibt bg/ und anker.json
import cv2,json,os,sys,numpy as np,glob
from concurrent.futures import ThreadPoolExecutor
R='/home/claude/v3d/rh/';nur=sys.argv[1].split(',') if len(sys.argv)>1 else None
def splat(F,u,a,b):  # Fluss an den Zwischenzeitpunkt tragen; schlechte Treffer zuerst, gute zuletzt
    h,w=F.shape[:2];yy,xx=np.mgrid[0:h,0:w];wb=cv2.remap(b,(xx+F[...,0]).astype(np.float32),(yy+F[...,1]).astype(np.float32),1,borderMode=1);er=cv2.GaussianBlur(cv2.absdiff(a,wb).sum(2).astype(np.float32),(0,0),1.5)
    o=np.argsort(-er.ravel(),kind='stable');fx,fy=F[...,0].ravel()[o],F[...,1].ravel()[o];X=np.rint(xx.ravel()[o]+u*fx).astype(np.int32);Y=np.rint(yy.ravel()[o]+u*fy).astype(np.int32);k=(X>=0)&(X<w)&(Y>=0)&(Y<h);T=np.zeros((h,w,2),np.float32);M=np.zeros((h,w),np.float32);T[Y[k],X[k],0]=fx[k];T[Y[k],X[k],1]=fy[k];M[Y[k],X[k]]=1
    R=T.copy();D=M.copy()
    for s in(1.2,3,8,25):
        m=cv2.GaussianBlur(M,(0,0),s);t=cv2.GaussianBlur(T,(0,0),s)/np.maximum(m,1e-4)[...,None];z=(D<.5)&(m>.02);R[z]=t[z];D[z]=1
    return cv2.blur(cv2.medianBlur(R[...,0],5),(7,7)),cv2.blur(cv2.medianBlur(R[...,1],5),(7,7))
J=json.load(open('time_v.json'));FI={};TG={}
for l in J['lines']:
    FI.setdefault(l['sc'],l['t'])
    for w in l['words']:
        if w.get('tag'):TG[l['sc']+w['tag']]=w['t']
SH=[('hook',0),('start',FI['start']-.2),('gans',FI['vogel']-.2),('tw',TG['vogeleng']+.45),('stadt',FI['stadt']-.15),('wahl',FI['wahl']-.15),('fluss',FI['fluss']-.15),('br1',FI['bruecke']-.15),('br2',TG['brueckebrace']-1.45),('platsch',FI['quiet']+1.1),('rett',FI['rettung']-.15),('ende',FI['frage']-.15)]
x_=np.arange(256)/255.
def kurve(k,g):y=np.clip(x_,0,1)**g;y=y+(k*(y-.5)*(1-np.abs(2*y-1))*1.);return (np.clip(y,0,1)*255).astype(np.uint8)
LUT=np.dstack([kurve(.55,1.06),kurve(.6,1.0),kurve(.62,.93)])  # B G R: Kontrast, warme Lichter
def grade(o):
    o=cv2.LUT(o,LUT);h=cv2.cvtColor(o,cv2.COLOR_BGR2HSV);h[...,1]=np.minimum(255,h[...,1].astype(np.uint16)*118//100).astype(np.uint8);o=cv2.cvtColor(h,cv2.COLOR_HSV2BGR)
    s=cv2.resize(o,(270,480),interpolation=cv2.INTER_AREA);m=np.clip(s.astype(np.float32)-205,0,50)*2.2;m=cv2.GaussianBlur(m,(0,0),9)+cv2.GaussianBlur(m,(0,0),28);return cv2.add(o,cv2.resize(np.clip(m*.26,0,255).astype(np.uint8),(1080,1920)))
N=int((json.load(open('time_v.json'))['end']+3.2)*30);os.makedirs('bg',exist_ok=True);dis=None;out=[]
for i,(n,a) in enumerate(SH):
    e=SH[i+1][1] if i+1<len(SH) else 99
    if not os.path.exists(R+n+'/an.json'):continue
    an=json.load(open(R+n+'/an.json'));an=[an[k] for k in sorted(an,key=int)];out.append({'n':n,'a':a,'an':an})
    if nur and n not in nur:continue
    im=[cv2.imread(f'{R}{n}/f{k:03d}.jpg') for k in range(len(an))];dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);dis.setFinestScale(1);dis.setPatchSize(12);dis.setPatchStride(3);dis.setGradientDescentIterations(40);dis.setVariationalRefinementIterations(8);h,w=im[0].shape[:2];gx,gy=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32));gr=[cv2.cvtColor(x,6) for x in im];c={}
    def fl(k):
        if k not in c:c.clear();c[k]=(dis.calc(gr[k],gr[k+1],None),dis.calc(gr[k+1],gr[k],None))
        return c[k]
    for f in range(round(a*30),min(N,round(e*30))):
        t=f/30;k=0
        while k<len(an)-2 and an[k+1]['t']<=t:k+=1
        u=float(np.clip((t-an[k]['t'])/(an[k+1]['t']-an[k]['t']),0,1))
        if u<.02:o=im[k]
        elif u>.98:o=im[k+1]
        else:
            F,B=fl(k);fx,fy=splat(F,u,im[k],im[k+1]);x=cv2.remap(im[k],gx-fx*u,gy-fy*u,1,borderMode=1);y=cv2.remap(im[k+1],gx+fx*(1-u),gy+fy*(1-u),1,borderMode=1)
            d=cv2.GaussianBlur(cv2.absdiff(x,y).sum(2).astype(np.float32),(0,0),2);w_=np.clip((d-36)/40,0,1);v_=np.clip((u-.5)*6+.5,0,1);q_=(u*(1-w_)+v_*w_)[...,None];o=(x*(1-q_)+y*q_).astype(np.uint8)
        o=cv2.resize(o,(1080,1920),interpolation=cv2.INTER_CUBIC);b=cv2.GaussianBlur(o,(0,0),1.6);o=cv2.addWeighted(o,1.5,b,-.5,0);o=grade(o);cv2.imwrite(f'bg/{f:05d}.jpg',o,[1,93])
    print(n,'ok',flush=True)
json.dump(out,open('anker.json','w'))
