# new story: voice track, word times, and for every scene the map from new film time to its own old time
import numpy as np,json,re,subprocess,sys
from scipy.interpolate import PchipInterpolator as PC
import scipy.io.wavfile as wf
sys.path.insert(0,'film');import sejajar
SR=48000;CL='highpass=f=70,acompressor=threshold=-28dB:ratio=3:attack=4:release=110:makeup=6'
rd=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',CL,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,'f4').astype(float)
SRC={'L':rd('film/suara/lucan2.mp3'),'A':rd('film/suara/adam.mp3')};clean=lambda t:re.sub(r"[^a-z']",'',t.lower())
al=lambda f:[(re.sub(r'\(\d\)','',w),a,b) for w,a,b in json.load(open(f)) if w[0]!='<']
WL=al('film/suara/lucan2.json');WA=al('film/suara/adam.json')
TL="""He drilled holes in a pizza box, then jumped into the ocean with it. And the holes were the smart part. The whole dock bets a hundred bucks he's wrong. He takes the bet. You see, his rival already has a better box. Solid steel. Airtight. Five hundred bucks. So down they go, side by side. Ten minutes in, the lights go out. Eleven minutes in, the steel starts to cry. Then... BANG! Five hundred dollars, flat as a pancake. The pizza box? Not a wrinkle. So he comes back with a five thousand dollar box. BANG! Thicker pancake. So he buys a bank vault. BANG! World's most expensive frisbee. Meanwhile, the scrap lady has never been richer. She names her yacht Pancake. Wait, why is the cardboard fine? You see, deep water crushes air. Squeeze an empty bottle. Crunch! Now squeeze a full one. Good luck. The steel box locked its air in. The holes let the water in. Nothing left to crush. So the rival finally gets it. Holes are the smart part. He drills twelve. In his boat.""".split()
assert len(TL)==len(WL) and all(clean(a)==clean(b[0]) for a,b in zip(TL,WL)),(len(TL),len(WL))
WL=[(t,a,b) for (w,a,b),t in zip(WL,TL)];WA=[(t,a,b) for (w,a,b),t in zip(WA,"Hey! Extra holes! Hold the pizza! Where's the box?".split())]
# one take of the whole script at its own speed; only the silences between sentences are chosen here
S=[('L',.03,3.16,.09),('L',3.36,4.95,.10),('L',5.22,7.30,.09),('A',0,.41,.07),('A',.55,1.54,.09),('A',1.72,2.67,.18),('L',7.73,8.46,.16),
('L',8.67,9.12,.05),('L',9.26,11.43,.10),('L',11.61,12.46,.10),('L',12.74,13.25,.17),('L',13.49,14.48,.26),('L',14.84,15.72,.06),('L',15.87,16.83,.14),
('L',17.19,18.00,.07),('L',18.18,19.00,.14),('L',19.33,20.30,.07),('L',20.52,21.99,.16),('L',22.33,22.71,.30),('L',22.96,23.56,.24),
('L',23.82,25.99,.13),('L',26.30,27.06,.10),('L',27.28,27.92,.18),('L',28.25,30.93,.20),('L',31.20,31.76,.20),('L',31.95,32.87,.13),('L',33.08,34.44,.60),('L',34.68,35.23,.30),('L',35.38,37.27,.18),
('L',37.54,40.03,.12),('L',40.33,41.94,.22),('L',42.26,42.45,.10),('L',42.66,44.13,.16),('L',44.54,44.84,.06),('L',44.93,46.62,.12),('L',46.90,47.85,.12),('L',48.17,48.72,.14),('L',49.00,50.04,.10),('L',50.36,50.95,.13),
('L',51.11,53.14,.11),('L',53.45,54.78,.12),('L',55.11,56.17,.18),('L',56.47,58.10,.10),('L',58.29,59.63,.11),('L',59.92,60.83,.26),('L',61.15,61.84,0)]
NEW={}
OWN=[min([(x[1],x[2]) for x in S if x[0]=='L'],key=lambda s:max(s[0]-(p+q)/2,(p+q)/2-s[1],0)) for t,p,q in WL]
r=lambda x:np.sqrt((x[np.abs(x)>np.abs(x).max()*.08]**2).mean());ref=r(SRC['L']);tot=np.zeros(80*SR);T=.05;W=[];lucan={}
for s,a,b,g in S:
    if s in NEW:
        f=f'film/suara/{s}.wav'
        if s not in SRC:SRC[s]=rd(f)
        x0=SRC[s];b=len(x0)/SR;ws=[(t,p,q) for (w,p,q),t in zip([(w,p,q) for w,p,q in sejajar.align(pad(f),re.sub(r"[^a-z' ]",'',NEW[s].lower())) if w[0]!='<'],NEW[s].split())];ws=[(t,max(0,p-.15),q-.15) for t,p,q in ws];[ws.append((t,ws[-1][2]-.12*0+0,min(b,ws[-1][2]+.12))) for t in NEW[s].split()[len(ws):]]
    else:x0=SRC[s];ws=[(t,max(p,a),min(q,b)) for k,(t,p,q) in enumerate(WL) if OWN[k]==(a,b)] if s=='L' else [(t,p,q) for t,p,q in WA if p>=a-.03 and q<=b+.14]
    x=x0[int(max(0,a-.012)*SR):int((b+.02)*SR)].copy();d=20*np.log10(r(x)/ref);x*=10**(np.clip(-d*(.75 if d<0 else .45),-6,11)/20)*(1.0 if s!='A' else 1.0);n=int(.008*SR);x[:n]*=np.linspace(0,1,n);x[-2*n:]*=np.linspace(1,0,2*n);k=max(0,int((T-.012)*SR));tot[k:k+len(x)]+=x
    for t,p,q in ws:
        n0=len(W);W.append([round(T+p-a,3),round(T+min(q,b)-a,3),t,s])
        if s=='L':lucan.setdefault(round(p,2),[]).append(round(T+p-a,3))
    T+=b-a+g
D=round(W[-1][1]+.62,2);tot=tot[:int(D*SR)];tot*=.89/np.abs(tot).max();wf.write('film/suara/narasi3.wav',SR,(tot*32767).astype('int16'));json.dump(W,open('film/kata3.json','w'));print('durasi',D,'kata',len(W),'kata/dtk',round(len(W)/W[-1][1],2))
# ---- old times of Lucan's words
OH=al('film/suara/lama-hook.json');OR=al('film/suara/lama-rest.json');old=[(clean(w),a) for w,a,b in OH]+[(clean(w),a+11.70) for w,a,b in OR]
import difflib
seq=[]
for q in difflib.SequenceMatcher(None,[w for w,_ in old],[clean(w[2]) for w in W],autojunk=False).get_matching_blocks():
    if q.size>=2:seq+=[(old[q.a+n][1],W[q.b+n][0]) for n in range(q.size)]
print('jangkar',len(seq),'dari',len(old))
def warp(o0,o1,extra=[]):  # map for one scene; anchors a little outside its range too
    P=[]
    for o,n in sorted(seq+extra):
        if o0-.35<=o<=o1+.35 and(not P or(o-P[-1][0]>.22 and n-P[-1][1]>.18)):P.append((o,n))
    return P
def fn(P):
    n=np.array([p[1] for p in P]);o=np.array([p[0] for p in P]);f=PC(n,o)
    return lambda t:np.where(t<n[0],o[0]+(t-n[0])*.95,np.where(t>n[-1],o[-1]+(t-n[-1])*.95,f(np.clip(t,n[0],n[-1]))))
def inv(f,o,a=0,b=80):
    for _ in range(50):
        m=(a+b)/2
        if f(np.array([m]))[0]<o:a=m
        else:b=m
    return (a+b)/2
def at(t,k=1,s=None):return [w[0] for w in W if clean(w[2])==t and(s is None or w[3]==s)][k-1]
def en(t,k=1):return [w[1] for w in W if clean(w[2])==t][k-1]
E=[(23.265,at('bang',1))]
bang=[o for o in [x for x in seq] if abs(o[1]-at('bang',1))<.01]
for b in bang:seq.remove(b)
seq+=E;seq.sort()
SEG=[]
H=fn(warp(0,11.94));cut={'x':at('you')-.06}
for n,a,b in [('a',0,1.34),('b',1.15,2.22),('c',2.00,5.24),('d',5.06,7.62),('e',7.44,9.75),('f',9.57,11.94)]:SEG.append([n,max(0,inv(H,a)) if a>0 else 0,min(inv(H,b),cut['x']),H])
so=at('so',1);ten=at('ten');SEG+=[['x',cut['x'],so+.24,None],['y',so+.24,ten-.10,None]]
def old_seg(n,oa,ob,ta,tb):SEG.append([n,ta,tb,fn([p for p in warp(oa,ob) if ta-.4<=p[1]<=tb+.4])])
R=11.70;c1=at('comes')-.20;old_seg('B',6.94+R,15.7+R,ten-.24,c1)
b2,b3=at('bang',2),at('bang',3);v=at('buys')-.18;sc=at('meanwhile')-.05;w8=at('wait')-.05
SEG+=[['n1',c1,b2-.42,None],['m1',b2-.42,at('thicker')-.07,None],['n2',at('thicker')-.07,v,None],['n3',v,en('vault')+.12,None],['m2',en('vault')+.12,at("world's")-.06,None],['n4',at("world's")-.06,sc,None],['n5',sc,w8,None]]
c=at('you',2)-.05;d=at('squeeze',1)-.05;e=at('the',[k+1 for k,x in enumerate([w for w in W if clean(w[2])=='the']) if x[0]>at('luck')][0])-.05;f=at('let')-.38;g=at('nothing')-.05;z=at('finally')-.36
old_seg('Q',16.0+R,17.5+R,w8,c);old_seg('C',17.38+R,19.34+R,c,d);old_seg('D',19.16+R,22.98+R,d,e);old_seg('E',22.82+R,24.98+R,e,f);old_seg('F',24.82+R,26.34+R,f,g);old_seg('G',26.18+R,27.74+R,g,z);SEG.append(['n6',z,D,None])
out=[]
for n,a,b,fu in SEG:
    q={'n':n,'a':round(float(a),3),'b':round(float(b),3)}
    if fu is not None:
        g_=np.arange(a-.2,b+.3,1/30);m=fu(g_);q.update(t0=round(float(g_[0]),4),m=[round(float(x),3) for x in m]);print(f"{n} {a:6.2f}-{b:6.2f} lama {float(fu(np.array([a]))[0]):6.2f}-{float(fu(np.array([b]))[0]):6.2f} laju {np.diff(m).min()*30:.2f}-{np.diff(m).max()*30:.2f}")
    else:print(f"{n} {a:6.2f}-{b:6.2f} ({b-a:.2f})")
    out.append(q)
PL=json.load(open('film/peta.lama.json'));kl=[w for w in PL['kata']];BL=[q for q in PL['seg'] if q['n']=='B'][0];BN=[q for q in out if q['n']=='B'][0]
i0=[k for k,w in enumerate(kl) if w[2]=='ten'][0];i1=[k for k,w in enumerate(kl) if w[2]=='wrinkle'][0];m0=[k for k,w in enumerate(W) if clean(w[2])=='ten'][0]
assert [w[2] for w in kl[i0:i1+1]]==[clean(w[2]) for w in W[m0:m0+i1-i0+1]]
Pn=[BN['a']];Po=[BL['a']]
for k in range(i0,i1+1):
    n,o=W[m0+k-i0][0],kl[k][0]
    if n-Pn[-1]>.22 and o-Po[-1]>.22 or kl[k][2]=='bang':
        if kl[k][2]=='bang' and n-Pn[-1]<.12:Pn.pop();Po.pop()
        Pn.append(n);Po.append(o)
Pn.append(BN['b']);Po.append(BL['b']);fd=PC(Pn,Po);g_=BN['t0']+np.arange(len(BN['m']))/30;BN['d']=[round(float(np.where(t<Pn[0],Po[0]+t-Pn[0],np.where(t>Pn[-1],Po[-1]+t-Pn[-1],fd(np.clip(t,Pn[0],Pn[-1]))))),3) for t in g_];print('kamera laut: laju',round(np.diff(BN['d']).min()*30,2),'-',round(np.diff(BN['d']).max()*30,2))
json.dump({'dur':D,'seg':out,'kata':[[w[0],w[1],clean(w[2])] for w in W]},open('film/peta.json','w'));print(' '.join(f'{a:.1f}:{t}' for a,b,t,s in W))
