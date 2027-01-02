import sys,re,json,numpy as np,soundfile as sf,sherpa_onnx as so
from scipy.signal import resample_poly,butter,sosfiltfilt
import os
sys.path.insert(0,os.getcwd())
from script import L
HIER=os.path.dirname(os.path.abspath(__file__));TTS=os.environ.get('TTS','/home/claude/tts')
sid,name,spd=int(sys.argv[1]),sys.argv[2],float(sys.argv[3]);only=sys.argv[4:] 
d=TTS+'/kokoro-multi-lang-v1_0/'
T=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(kokoro=so.OfflineTtsKokoroModelConfig(model=d+'model.onnx',voices=d+'voices.bin',tokens=d+'tokens.txt',data_dir=d+'espeak-ng-data',dict_dir=d+'dict',lexicon=d+'lexicon-us-en.txt,'+d+'lexicon-zh.txt'),num_threads=2)))
w=TTS+'/sherpa-onnx-whisper-base/base-'
A=so.OfflineRecognizer.from_whisper(encoder=w+'encoder.int8.onnx',decoder=w+'decoder.int8.onnx',tokens=w+'tokens.txt',language='en',num_threads=2)
def asr(s,sr):
    st=A.create_stream();st.accept_waveform(16000,resample_poly(np.pad(s,(int(.4*sr),int(.3*sr))),16000,sr).astype('float32'));A.decode_stream(st);return st.result.text
t=.3;out=[];ch=[];prev=None
def syl(b):
    n=sum(max(1,len(re.findall('[aeiouy]+',p.lower()))-(p.lower().endswith('e') and len(re.findall('[aeiouy]+',p.lower()))>1)) for p in re.split(r'[-\s]',re.sub(r"[^\w\s-]",'',b)) if p);return n+.055*len(b)
for sc,line,gap in L:
    tk=[];tag=None
    for x in line.split():
        if x[0]=='#':tag=x[1:];continue
        a,_,b=x.partition('|');tk.append([a,b or a,tag]);tag=None
    # Token mit Sprechtext ohne Leerzeichen zusammengesetzt
    sp=' '.join(b.replace('-',' ') for _,b,_ in tk)
    au=T.generate(sp,sid=sid,speed=1.0);s=np.array(au.samples,dtype=np.float32);sr=au.sample_rate
    import subprocess
    s=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-af',f'rubberband=tempo={spd}:transients=crisp:formant=preserved:pitchq=quality','-f','f32le','-'],input=np.concatenate([np.zeros(2400,np.float32),s,np.zeros(4800,np.float32)]).tobytes(),capture_output=True,check=True).stdout,dtype=np.float32).copy()
    k=np.where(np.abs(s)>.0025)[0];s=s[max(0,k[0]-int(.03*sr)):k[-1]+int(.03*sr)];D=len(s)/sr
    # lange Atempausen im Satz kuerzen
    hh=int(.01*sr);en=np.array([np.abs(s[i:i+hh]).max() for i in range(0,len(s),hh)]);keep=np.ones(len(s),bool);i=0
    while i<len(en):
        j=i
        while j<len(en) and en[j]<.006:j+=1
        if j-i>38:keep[(i+18)*hh:(j-18)*hh]=False
        i=max(j,i+1)
    s=s[keep];D=len(s)/sr
    # Pausen im Ton finden und Satzzeichen zuordnen
    h=int(.01*sr);e=np.array([np.sqrt((s[i:i+h]**2).mean()) for i in range(0,len(s)-h,h)]);q=e<.02*max(e.max(),.1)/.3;gaps=[];i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]:j+=1
            if j-i>=9 and i>5 and j<len(q)-3:gaps.append((i*.01,j*.01))
            i=j
        else:i+=1
    W=[syl(b) for _,b,_ in tk];br=[i for i,(a,b,_) in enumerate(tk[:-1]) if b[-1] in '.,?!:']
    speech=D-sum(b-a for a,b in gaps);rate=speech/sum(W)
    # dynamische Zuordnung: jede Satzzeichengrenze hoechstens eine Pause
    import itertools
    best=None;nb,ng=len(br),len(gaps)
    for m in range(min(nb,ng),-1,-1):
        for bs in itertools.combinations(range(nb),m):
            for gs in itertools.combinations(range(ng),m):
                pts=[(0,0.,0.)]+[(br[x]+1,gaps[y][0],gaps[y][1]) for x,y in zip(bs,gs)]+[(len(tk),D,D)];c=0
                for (i0,_,t0),(i1,t1,_) in zip(pts,pts[1:]):
                    ws=sum(W[i0:i1]);c+=((t1-t0)-ws*rate)**2/(ws*rate+.1)
                c+=.03*(min(nb,ng)-m)
                if best is None or c<best[0]:best=(c,pts)
        if nb*ng>40 and best:break
    pts=best[1];tm=[]
    for (i0,_,t0),(i1,t1,_) in zip(pts,pts[1:]):
        ws=sum(W[i0:i1]);c=t0
        for i in range(i0,i1):dd=(t1-t0)*W[i]/ws;tm.append((c,c+dd));c+=dd
    if prev and prev!=sc:t+=.34
    t+=gap if '#nothing' in line or '#morning' in line else gap*.9+.05
    out.append(dict(sc=sc,t=round(t,3),e=round(t+D,3),words=[dict(w=a,t=round(t+x,3),e=round(t+y,3),tag=g) for (a,_,g),(x,y) in zip(tk,tm)]))
    ch.append((t,s));print(f'{t:6.2f} {D:5.2f} {sc:6} {asr(s,sr)}',flush=True);t+=D+.13;prev=sc
v=np.zeros(int((t+2)*sr),dtype=np.float32)
for a,s in ch:i=int(a*sr);v[i:i+len(s)]+=s
sf.write(f'voice_{name}.wav',v,sr);json.dump(dict(lines=out,end=t),open(f'time_{name}.json','w'));print('ENDE',t,sr)
