# 3D-Schluesselbilder -> 30 fps per optischem Fluss; schreibt bg/ und anker.json
import cv2,json,os,sys,numpy as np,glob
from concurrent.futures import ThreadPoolExecutor
R='/home/claude/v3d/r/';nur=sys.argv[1].split(',') if len(sys.argv)>1 else None
SH=[('A',0),('B',5.1),('B2',7.42),('D1',9.4),('D2',12.2),('F_E',14.4),('M',20.4),('G',26.3),('H1',32.3),('H2',34.75),('I',39.72),('J',44.4)]
N=int((json.load(open('time_v.json'))['end']+3.2)*30);os.makedirs('bg',exist_ok=True);dis=None;out=[]
for i,(n,a) in enumerate(SH):
    e=SH[i+1][1] if i+1<len(SH) else 99
    if not os.path.exists(R+n+'/an.json'):continue
    an=json.load(open(R+n+'/an.json'));an=[an[k] for k in sorted(an,key=int)];out.append({'n':n,'a':a,'an':an})
    if nur and n not in nur:continue
    im=[cv2.imread(f'{R}{n}/f{k:03d}.jpg') for k in range(len(an))];dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);h,w=im[0].shape[:2];gx,gy=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32));gr=[cv2.cvtColor(x,6) for x in im];c={}
    def fl(k):
        if k not in c:c.clear();c[k]=(dis.calc(gr[k],gr[k+1],None),dis.calc(gr[k+1],gr[k],None))
        return c[k]
    for f in range(round(a*30),min(N,round(e*30))):
        t=f/30;k=0
        while k<len(an)-2 and an[k+1]['t']<=t:k+=1
        u=float(np.clip((t-an[k]['t'])/(an[k+1]['t']-an[k]['t']),0,1))
        if n=='D1' and an[k]['t']<11.38<=an[k+1]['t']:o=im[k] if t<11.38 else im[k+1]
        elif u<.02:o=im[k]
        elif u>.98:o=im[k+1]
        else:
            F,B=fl(k);x=cv2.remap(im[k],gx-F[...,0]*u,gy-F[...,1]*u,1,borderMode=1);y=cv2.remap(im[k+1],gx-B[...,0]*(1-u),gy-B[...,1]*(1-u),1,borderMode=1);o=cv2.addWeighted(x,1-u,y,u,0)
        o=cv2.resize(o,(1080,1920),interpolation=cv2.INTER_CUBIC);b=cv2.GaussianBlur(o,(0,0),1.6);o=cv2.addWeighted(o,1.45,b,-.45,0);cv2.imwrite(f'bg/{f:05d}.jpg',o,[1,93])
    print(n,'ok',flush=True)
json.dump(out,open('anker.json','w'))
