# Every effect from Epidemic Sound. The old mixers still say what is needed (name, moment, pitch, length);
# here each request gets a real event out of the Epidemic files of that kind: same place for the hit, same loudness, never the same take twice in a row.
import numpy as np,subprocess,glob,os,json
from scipy.signal import butter,sosfilt
SR=48000;DIR='musik/sfx/';HQ='musik/sfx_hq/'
bub=[6,7,8,10];plop=[0,2,22,20];spl=[21,23,19,18];big=[160,159,156,157];pap=[13,12,14];card=[174,176,175];money=[24,25,26,27,28,29];wood=[166,165,167,162]
clang=[55,56,60,57,61];knock=[194,196,199];creak=[188,192,190];wf=[39,44,43,42,38];ws=[203,205,201,202,41];sw=[200,202,203,41,205];wl=[96,97,93,95];deep=[34,30,35,32]
coin=[62,66];bell=[169,170];hen=[76,77,80,79];lm=[71,72,70,73];lf=[112,117,118,115,116];lc=[46,47,48,49,50,53];evil=[69];drill=[132,131];gm=[100,102,103,105,101,104];gf=[84,85,87];ef=[122,126,125,127]
latch=[219,215,217];hatch=[210,208,211];boing=[147,144,148,146];gush=[106,111];plas=[228,232,233,234];feet=[150,153];eng=[240,236]
M={'WATRBubl_WaterBubbles_LOOP_01':bub,'3-164592':plop,'3-164593':big,'3-164594':big,'3-164595':spl,'5-241846':spl,'PAPRHndl_PaperCrumple_OS_01':pap,'PAPRImpt_PaperBallDrop_OS_01':card,'PAPRHndl_BookPageTurns_OS_01':money,'WOODImpt_LargeWoodDrop_OS_01':wood,
 'METLImpt_MetalObjDrop_OS_04':clang,'METLImpt_MetalObjDrop_OS_02':clang,'METLImpt_BucketDrop_OS_01':clang,'METLImpt_MetalHitSurface_OS_01':knock,'METLImpt_MetalHitSurface_OS_03':knock,'METLFric_ScratchCreepy_OS_01':creak,'METLFric_ScratchCreepy_OS_02':creak,'METLFric_ScratchCreepyReverb_OS_01':creak,
 'PLASImpt_PlasticObjDrop_OS_01':plas,'OBJCoin_CoinDrop_OS_01':coin,'UIMisc_BelltreeUp_OS_01':bell,'UIMisc_BelltreeDown_OS_01':[171],'4-232495':hen,'BIRDFowl_Chicken_OS_01':hen,'VOXLaff_Male02Laugh_OS_01':lm,'VOXLaff_Male02Laugh_OS_03':lm,'VOXLaff_Male01Laugh_OS_01':lm,
 'VOXLaff_Female01Laugh_OS_02':lf,'VOXLaff_Female01Laugh_OS_03':lf,'VOXLaff_Female02Laugh_OS_02':lf,'VOXLaff_Female02Laugh_OS_03':lc,'VOXLaff_EvilLaugh_OS_01':lc,'VOXLaff_EvilLaugh_OS_02':evil,'TOOLPowr_PowerTool_OS_03':drill,
 'VOXMale_Male01Hurt_OS_01':gm,'VOXMale_Male01Hurt_OS_02':gm,'VOXMale_Male01Hurt_OS_03':gm,'VOXFem_Female01Hurt_OS_01':gf,'VOXFem_Female01Hurt_OS_02':gf,'VOXFem_Female01Hurt_OS_03':gf,'VOXEfrt_Male01Effort_OS_01':ef,'VOXEfrt_Male02Effort_OS_01':ef,
 'OBJLug_CaseClose_OS_01':latch,'DOORMetl_HatchClose_OS_01':hatch,'TOONBoing_BounceCartoony_OS_01':boing,'TOONBoing_BounceCartoony_OS_02':boing,'TOONBoing_BounceCartoony_OS_03':boing,'TOONBoing_BounceCartoony_OS_04':boing,'WATRPlmb_ToiletFlushEuropean_OS_01':gush,
 'AMBSea_BeachWavesStonesBirds_LOOP_01':[141],'WATRLap_WaterLapping_LOOP_01':[141],'VEHCar_CarEngineHigh_LOOP_01':eng,'3-119455':eng,'CERMImpt_CeramicSmallImpact_OS_01':[164],'5-221568':[142],'REMUK':[180,182,187]}
for i in range(1,6):M[f'FGHTImpt_Kick_OS_0{i}']=deep;M[f'FEETHmn_ShoeConcreteRun_OS_0{i}']=feet
for i in(1,2):M[f'FEETHmn_ShoeConcreteLand_OS_0{i}']=feet
for i in range(1,7):M[f'SWSH_Swoosh_OS_0{i}']=sw
for i in(1,2,3):M[f'WHSH_WhooshSmall_OS_0{i}']=ws;M[f'WHSH_WhooshMedium_OS_0{i}']=wf
SILENT={'MUSCStngr_LossMallet_OS_01','MUSCStngr_BanjoHumorous_OS_01','MUSCStngr_BanjoHumorous_OS_02'}   # little tunes: they would fight the song
hp=butter(2,250,'high',fs=SR,output='sos')
def file(i):return DIR+f'p{i}.mp3'      # the choice is made on the preview, so it never changes ...
_Q={}
def asli(i):                            # ... the sound itself comes from the licensed original, shifted to the same start and level
    if i not in _Q:
        q=glob.glob(HQ+f'{i}_*');a=snd(i)
        if not q:_Q[i]=None             # never audible under voice and music: left out
        else:
            y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',q[0],'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,'f4').astype(float)
            n=min(len(a),len(y),8*SR);F=1<<(2*n-1).bit_length();c=np.fft.irfft(np.fft.rfft(y[:n],F)*np.conj(np.fft.rfft(a[:n],F)),F);k=int(c.argmax());k=k-F if k>F//2 else k
            y=y[k:] if k>=0 else np.concatenate([np.zeros(-k),y]);y=np.pad(y,(0,max(0,len(a)-len(y))))[:len(a)];m=n-abs(k)-10;r=float(np.corrcoef(a[:m],y[:m])[0,1]);_Q[i]=y;COCOK[i]=(round(r,3),k)
    return _Q[i]
COCOK={}
_F={};_E={};USED={}
def snd(i):
    if i not in _F:_F[i]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',file(i),'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,'f4').astype(float)
    return _F[i]
env=lambda x,h=480:np.sqrt(np.add.reduceat(x[:len(x)//h*h]**2,np.arange(0,max(h,len(x)//h*h),h))/h+1e-14) if len(x)>=h else np.array([np.abs(x).max() if len(x) else 0.])
def feat(x):
    e=env(x);k=int(e.argmax());on=np.where(e>e[k]*.12)[0];S=np.abs(np.fft.rfft(x[:SR*2]*np.hanning(min(len(x),SR*2)))) ;f=np.fft.rfftfreq(min(len(x),SR*2),1/SR);c=(S*f).sum()/(S.sum()+1e-9);return k*.01,(on[-1]-on[0]+1)*.01,c,(k-on[0])*.01
def loud(x):   # as a phone gives it: loudest tenth of a second above 250 Hz, plus a little of the full sound
    y=sosfilt(hp,x);a=env(y,2400).max();b=env(x,2400).max();return (.8*a*a+.2*b*b)**.5
def events(i):
    if i in _E:return _E[i]
    x=snd(i);e=env(x);t=e>e.max()*10**(-26/20);L=[];j=0
    while j<len(t):
        if t[j]:
            k=j
            while k<len(t) and t[k:k+18].any():k+=1
            if k-j>3:
                a=max(0,j-1);seg=x[a*480:(k+2)*480]
                if e[j:k].max()>e.max()*10**(-15/20):L.append((a*480,(k+2)*480)+feat(seg))
            j=k
        else:j+=1
    _E[i]=L;return L
last={}
def get(n,p,old,loop=0):
    """old: the sound the film used here, already cut and pitched. Returns its replacement, ready to be placed at the same start."""
    if n in SILENT:return np.zeros(480)
    kind=M[n];old=old/(np.abs(old).max()+1e-9);tp,du,ce,at=feat(old);LO=loud(old)
    if n.startswith('AMBSea') or n.startswith('WATRLap'):x=asli(141);L=max(len(old),int(6*SR));x=x[int(20*SR):int(20*SR)+L].copy();USED[141]=1;return x*LO/loud(x)
    if n.startswith('WATRBubl') and len(old)>2.2*SR or loop:x=asli(9).copy();USED[9]=1;x=x[int(.5*SR):int(.5*SR)+max(len(old),int(8*SR))];return x*LO/loud(x)
    C=[]
    for i in kind:
        for ev in events(i):
            d,c,a=ev[3],ev[4],ev[5];C.append((abs(np.log(max(.05,min(d,3))/max(.05,min(du,3))))+.7*abs(np.log(c/max(80,ce)))+2.0*abs(min(a,.6)-min(at,.6))+(1.2 if last.get(n,[None])[-1]==(i,ev[0]) else .5 if (i,ev[0]) in last.get(n,[]) else 0),i,ev))
    _,i,ev=min(C,key=lambda q:q[0]);last[n]=(last.get(n,[])+[(i,ev[0])])[-3:];USED[i]=USED.get(i,0)+(asli(i) is not None)
    q=float(np.clip(p**.45,.72,1.3));x=asli(i)
    if x is None:return np.zeros(max(480,len(old)))
    x=x[ev[0]:min(len(x),max(ev[1],ev[0]+int(.05*SR)))]
    if abs(q-1)>.02:x=np.interp(np.arange(0,len(x)-1,q),np.arange(len(x)),x)
    pk=int(env(x).argmax()*480);s=pk-int(tp*SR);x=x[s:] if s>=0 else np.concatenate([np.zeros(-s),x]);m=max(len(old),min(len(x),int(1.5*len(old)+.12*SR)));x=x[:m].copy();o=min(len(x)//3,int(.06*SR));x[-o:]*=np.linspace(1,0,o)
    y=x*LO/(loud(x)+1e-9);z=np.abs(y).max();return y if z<1.5 else y*1.5/z
