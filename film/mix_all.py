# the whole film: approved opening (0-11.94) + the rest
import os,numpy as np,subprocess,glob,json,sys
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
_w=json.load(open('film/warp.json'));_m=np.array(_w['m']);_g=np.arange(len(_m))*_w['step'];IV=lambda o:float(o if o<=0 else np.interp(o,_m,_g))  # old film time -> new film time
SR=48000;OFF=11.70;D=_w['dur'];N=int(SR*D);OC=glob.glob(os.environ.get('SND','bunyi-lama')+'/mos/**/ogg',recursive=True)[0];ES=os.environ.get('SND','bunyi-lama')+'/esc/audio';used={}
def src(n):return f'{OC}/{n}.ogg' if '_' in n else glob.glob(f'{ES}/{n}*.wav')[0]
C={}
def load(n,p=1.0,a=0,b=None):
    k=(n,p,a,b)
    if k not in C:
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',src(n),'-f','f32le','-ac','1','-ar',str(int(SR/p)),'-'],capture_output=True).stdout,'f4').copy();C[k]=x[int(a/p*SR):int(b/p*SR) if b else None];used[n]=1
    return C[k]
FX=np.zeros((N,2));UW=np.zeros((N,2))
def P(n,t,db,pan=0,p=1.0,a=0,b=None,fi=.003,fo=.03,f=None,bus=None,loop=0):
    x=load(n,p,a,b).astype(float).copy();x/=np.abs(x).max()+1e-9
    if loop:
        m=int(loop*SR);q=int(.25*SR);r=np.zeros(m+len(x));s=0;w=np.ones(len(x));w[:q]=np.linspace(0,1,q);w[-q:]=np.linspace(1,0,q)
        while s<m:r[s:s+len(x)]+=(x*w)[:len(r)-s];s+=len(x)-q
        x=r[:m]
    if f:x=sosfilt(butter(2,f[1],f[0],fs=SR,output='sos'),x)
    m=len(x);i=max(1,int(fi*SR));o=max(1,min(int(fo*SR),m//2));x[:i]*=np.linspace(0,1,i);x[-o:]*=np.linspace(1,0,o)
    s=int(IV(t+OFF)*SR);k=max(0,-s);s=max(0,s);x=x[k:k+N-s];g=10**(db/20);an=(pan+1)*np.pi/4;B=FX if bus is None else bus;B[s:s+len(x),0]+=x*g*np.cos(an)*1.414;B[s:s+len(x),1]+=x*g*np.sin(an)*1.414
L=lambda a,b:IV(b+OFF)-IV(a+OFF)
W=lambda a,b,db,f=700:P('WATRBubl_WaterBubbles_LOOP_01',a,db,0,p=.7,loop=L(a,b),fi=.15,fo=.18,f=('low',f))
AIR=lambda a,b,db=-29:P('AMBSea_BeachWavesStonesBirds_LOOP_01',a,db,0,a=3,b=3+L(a,b),fi=.10,fo=.12)
HEN=lambda t,db,pan=0,p=1.2,a=2.75,b=3.1:P('BIRDFowl_Chicken_OS_01',t,db,pan,p=p,a=a,b=b)
# ---- A. under the pier
W(.05,19.25,-24);P('3-164595',.02,-13,0,b=1.2,fo=.4);P('WATRBubl_WaterBubbles_LOOP_01',.05,-15,.1,a=.3,b=1.4,fi=.05,fo=.5)
P('METLImpt_MetalObjDrop_OS_04',.70,-15,.3,p=.8,b=.6);P('METLImpt_MetalObjDrop_OS_02',1.00,-20,-.3,p=.8);P('SWSH_Swoosh_OS_01',1.38,-14,.2);P('UIMisc_BelltreeUp_OS_01',1.48,-22,.2,a=.2,b=1.1,fo=.5);P('SWSH_Swoosh_OS_06',2.32,-18)
for t in(2.76,3.02):P('METLImpt_MetalHitSurface_OS_01',t,-7,.1,p=.85);P('WOODImpt_LargeWoodDrop_OS_01',t,-15,.1,p=1.3)
P('OBJLug_CaseClose_OS_01',3.62,-12,.1);P('SWSH_Swoosh_OS_02',3.95,-18);P('OBJCoin_CoinDrop_OS_01',4.44,-14,.2);P('PLASImpt_PlasticObjDrop_OS_01',4.60,-17,.2,p=1.5)
P('VOXLaff_Male02Laugh_OS_01',4.76,-14,.3,p=.92,b=.75,fo=.15);HEN(5.10,-21,-.3)
P('METLImpt_MetalObjDrop_OS_02',5.50,-9,0,p=.75);P('METLImpt_MetalObjDrop_OS_04',5.52,-11,.2,p=.6,b=.7);P('WHSH_WhooshMedium_OS_01',5.50,-8,0,p=.7);P('WATRBubl_WaterBubbles_LOOP_01',5.55,-9,0,a=.5,b=2.2,fi=.08,fo=.8,p=.85);HEN(5.62,-14,-.3,a=2.7,b=3.2)
# ---- B. the dark
P('WHSH_WhooshSmall_OS_01',7.35,-18,0,p=.7);P('UIMisc_BelltreeDown_OS_01',7.86,-17,0,p=.55,b=.9,fo=.3)
for t,d in((8.28,-9),(8.40,-10)):P('PLASImpt_PlasticObjDrop_OS_01',t,d,-.1,p=1.7,b=.12)
P('METLFric_ScratchCreepyReverb_OS_01',8.42,-9,.3,p=.45,a=.2,b=1.5,fi=.15,fo=.5,f=('low',900));P('FGHTImpt_Kick_OS_01',8.60,-9,.2,p=.4);P('VOXMale_Male01Hurt_OS_02',8.72,-13,.3);HEN(8.80,-17,-.4)
for i,t in enumerate((8.72,9.92,10.28,10.62,10.94)):P('METLFric_ScratchCreepy_OS_01',t-.03,(-15,-9,-8,-7,-6)[i],.1,p=.62+.05*i,a=.15+.3*i,b=.42+.3*i,fo=.1);P('METLImpt_MetalHitSurface_OS_03',t,(-18,-12,-11,-10,-9)[i],.1,p=.55)
for t in(10.30,10.64,10.96):P('METLImpt_MetalHitSurface_OS_01',t+.03,-17,.4,p=2.2)
BG=11.565
P('FGHTImpt_Kick_OS_05',BG-.01,-1,0,p=.38);P('METLImpt_BucketDrop_OS_01',BG,-3,.1,p=.6);P('WOODImpt_LargeWoodDrop_OS_01',BG,-4,-.1,p=.5);P('3-164593',BG-.12,-7,0,b=.9,p=.8,fo=.3);P('PAPRHndl_PaperCrumple_OS_01',BG+.02,-9,0,p=.7,a=.3,b=.9,fo=.2);P('WATRBubl_WaterBubbles_LOOP_01',BG+.06,-7,0,a=.2,b=1.7,fo=.8,p=1.1);P('VOXMale_Male01Hurt_OS_01',BG+.08,-14,.3);HEN(BG+.12,-13,-.4,a=1.8,b=2.7,p=1.25)
P('METLImpt_BucketDrop_OS_01',12.68,-14,.2,p=1.5);P('TOONBoing_BounceCartoony_OS_02',13.24,-13,.2,p=.75);P('MUSCStngr_LossMallet_OS_01',13.98,-17,0,b=1.2,fo=.5)
P('SWSH_Swoosh_OS_04',14.38,-13,-.2);P('METLImpt_BucketDrop_OS_01',14.62,-24,.3,p=.8,f=('low',900))
for t in(15.12,15.36):P('PAPRImpt_PaperBallDrop_OS_01',t-.01,-4,.05,p=.75);P('WOODImpt_LargeWoodDrop_OS_01',t,-13,.05,p=1.7)
P('SWSH_Swoosh_OS_05',15.84,-9,.3);P('PAPRHndl_PaperCrumple_OS_01',15.94,-13,0,a=.33,b=.62);P('VOXMale_Male01Hurt_OS_03',15.98,-17,-.4,p=.9)
for t,p in((16.52,1.9),(16.80,1.6),(17.06,2.2)):P('TOONBoing_BounceCartoony_OS_01',t,-19,0,p=p,b=.3)
# ---- C. the duck
P('SWSH_Swoosh_OS_06',17.40,-14)
for i,t in enumerate((18.30,18.62,18.94)):P('TOONBoing_BounceCartoony_OS_03',t,-10,0,p=1.7-.35*i,b=.5);P('3-164592',t,-12,0,b=.45,p=1.1-.1*i);P('FGHTImpt_Kick_OS_02',t,-10-i*-1,0,p=.7)
HEN(18.66,-16,-.4);HEN(18.98,-13,-.4,p=1.3)
# ---- D. two bottles
AIR(19.15,23.0);P('SWSH_Swoosh_OS_03',19.18,-15);P('PLASImpt_PlasticObjDrop_OS_01',19.74,-15,-.2,p=1.1);P('PLASImpt_PlasticObjDrop_OS_01',19.98,-17,-.2,p=1.3)
P('PAPRHndl_PaperCrumple_OS_01',20.70,-3,-.1,p=.9,a=.28,b=.95,fo=.2);P('PLASImpt_PlasticObjDrop_OS_01',20.70,-5,-.1,p=.8);P('FGHTImpt_Kick_OS_04',20.69,-9,-.1,p=.9);P('PLASImpt_PlasticObjDrop_OS_01',20.75,-9,.1,p=2.4,b=.15);P('VOXLaff_EvilLaugh_OS_02',20.92,-15,-.3,b=.75,fo=.2);P('SWSH_Swoosh_OS_01',21.10,-11,-.3)
P('WOODImpt_LargeWoodDrop_OS_01',21.39,-7,0,p=1.05);P('FEETHmn_ShoeConcreteRun_OS_02',21.34,-15,-.6);P('FEETHmn_ShoeConcreteRun_OS_05',21.54,-15,-.5)
for i,t in enumerate((21.70,22.00,22.30)):P('VOXEfrt_Male01Effort_OS_01',t,-11,-.3,p=.9-.06*i);P('VOXEfrt_Male02Effort_OS_01',t+.03,-14,.4,p=1-.05*i)
for t in(22.05,22.36):P('3-164592',t,-12,-.1,b=.4,p=1.4)
P('VOXMale_Male01Hurt_OS_02',22.54,-13,-.3)
# ---- E F G H. why
W(22.9,36.45,-24);P('WHSH_WhooshMedium_OS_03',23.18,-13);P('DOORMetl_HatchClose_OS_01',23.42,-5,0,p=.95);P('OBJLug_CaseClose_OS_01',23.58,-9,.2)
for i,t in enumerate((23.86,24.12,24.38)):P('METLFric_ScratchCreepy_OS_01',t-.02,-9,0,p=.6+.06*i,a=.5+.3*i,b=.8+.3*i,fo=.1);P('METLImpt_MetalHitSurface_OS_03',t,-11,0,p=.6);P('TOONBoing_BounceCartoony_OS_04',t,-19,0,p=1.6-.2*i,b=.3)
for i,t in enumerate((25.02,25.14,25.30,25.44,25.60,25.76,25.92)):P(f'WHSH_WhooshSmall_OS_0{i%3+1}',t-.06,-16,(-.4,.4)[i%2],p=1.3+.1*(i%3));P('3-164592',t,-19,(-.4,.4)[i%2],b=.3,p=1.5)
P('WATRBubl_WaterBubbles_LOOP_01',24.95,-15,0,a=.4,b=1.7,fi=.1,fo=.3)
for i,t in enumerate((26.34,26.70,27.04)):P('VOXEfrt_Male02Effort_OS_01',t,-10,.2,p=.95-.08*i);P('PAPRHndl_PaperCrumple_OS_01',t,-17,.1,a=.33+.1*i,b=.60+.1*i)
P('VOXMale_Male01Hurt_OS_03',27.38,-17,.2,p=.8);P('SWSH_Swoosh_OS_02',27.62,-14)
for t in(27.86,28.12,28.33):P('3-164592',t,-18,-.2,b=.25,p=1.8)
P('SWSH_Swoosh_OS_04',28.36,-15,.2);HEN(28.60,-11,-.3,p=1.15);P('PAPRImpt_PaperBallDrop_OS_01',28.62,-13,-.2,p=1.3);P('WHSH_WhooshSmall_OS_03',28.68,-14,-.2)
# ---- I J. the bottom
P('WHSH_WhooshMedium_OS_02',29.35,-14,0,p=.6);P('FGHTImpt_Kick_OS_03',30.13,-3,0,p=.5);P('WOODImpt_LargeWoodDrop_OS_01',30.13,-10,0,p=.6);P('5-241846',30.15,-14,0,a=3.2,b=4.2,p=.7,fo=.5);P('TOONBoing_BounceCartoony_OS_01',30.55,-14,-.4,p=1.3);HEN(30.62,-20,-.4)
P('WHSH_WhooshSmall_OS_02',31.60,-17,.3,p=.6);P('WHSH_WhooshSmall_OS_01',32.18,-17,-.3,p=.6);P('SWSH_Swoosh_OS_06',33.05,-17)
for i in range(9):P('TOONBoing_BounceCartoony_OS_01',33.62+.055*i,-15-(i%3),(-.6,.6,.1)[i%3],p=1.3+.17*((i*5)%7),b=.3)
P('VOXMale_Male01Hurt_OS_01',33.68,-12,-.2);HEN(33.72,-13,-.5,a=2.7,b=3.2)
Q=np.random.RandomState(4)
for i in range(14):P('PAPRHndl_PaperCrumple_OS_01',34.12+.075*i,-13+Q.randint(-2,2),Q.uniform(-.6,.6),p=1.6+Q.uniform(0,.6),a=.33,b=.45,f=('high',500))
P('WHSH_WhooshMedium_OS_01',35.18,-12)
for i in range(16):P('PAPRHndl_PaperCrumple_OS_01',35.40+.058*i,-10+Q.randint(-2,2),Q.uniform(-.4,.4),p=1.1+Q.uniform(0,.6),a=.30+.03*i%.3,b=.46+.03*i%.3)
P('VOXMale_Male01Hurt_OS_02',35.74,-14)
# ---- K L. up and out
AIR(36.38,44.3);P('3-164593',36.46,-6,.1,b=.85,fo=.25);P('3-164595',36.60,-9,-.1,b=1.1,fo=.4);P('3-164592',36.95,-13,.3,b=.4);P('VOXFem_Female01Hurt_OS_03',36.64,-16,.4);P('WATRLap_WaterLapping_LOOP_01',36.8,-18,0,b=2.3,fi=.3,fo=.3)
P('SWSH_Swoosh_OS_03',38.34,-17);P('TOONBoing_BounceCartoony_OS_04',38.70,-15,0,p=.7,b=.7);P('WATRBubl_WaterBubbles_LOOP_01',38.82,-14,0,a=1.1,b=1.4,p=.8)
P('PAPRHndl_BookPageTurns_OS_01',39.04,-15,-.4,a=.33,b=.7,p=1.4);P('PAPRImpt_PaperBallDrop_OS_01',39.38,-6,-.2,p=1.0);P('VOXMale_Male01Hurt_OS_03',39.52,-17,-.5,p=.85);P('SWSH_Swoosh_OS_02',39.84,-14,.2)
P('WATRBubl_WaterBubbles_LOOP_01',40.84,-3,.05,a=1.1,b=1.62,p=.55,fi=.02,fo=.12);P('METLFric_ScratchCreepy_OS_02',40.86,-14,.05,p=.35,a=.2,b=.8,f=('low',500));P('VOXFem_Female01Hurt_OS_01',40.94,-16,-.4)
P('VOXLaff_Female01Laugh_OS_03',41.12,-20,.5,b=.8,fo=.3)
# ---- M N. the bill
for i,t in enumerate((41.52,41.80,42.08)):P('PAPRImpt_PaperBallDrop_OS_01',t-.01,-4,.1*i,p=.8);P('FGHTImpt_Kick_OS_02',t,-12,.1,p=1.1);P('METLImpt_MetalObjDrop_OS_04',t+.01,-18,.1,p=1.2,b=.4)
P('SWSH_Swoosh_OS_04',41.56,-18,.4);P('PAPRHndl_BookPageTurns_OS_01',42.48,-6,.1,a=.33,b=.85,p=1.0,fo=.15);P('OBJCoin_CoinDrop_OS_01',42.62,-14,.1)
P('PAPRHndl_BookPageTurns_OS_01',43.38,-18,-.3,a=.33,b=.6,p=1.6);HEN(43.84,-18,-.3);P('MUSCStngr_BanjoHumorous_OS_01',43.82,-10,0,b=.60,fo=.12)

_,v=wavfile.read('film/suara/narasi.wav');v=v.astype(float)/32767;v=np.pad(v,(0,max(0,N-len(v))))[:N]
def rms(x):y=x[np.abs(x)>.01];return np.sqrt((y**2).mean())
v*=10**(-15.5/20)/rms(v);F=FX*.80;h=np.load('film/fx-hook.npy');a,b=int(IV(11.70)*SR),len(h);F[a:b]*=np.linspace(0,1,b-a)[:,None]**.5;F[:b]+=h
env=np.sqrt(np.convolve(v*v,np.ones(4800)/4800,'same'));duck=1-.45*np.clip(env/env.max()*2.2,0,1);M=F*duck[:,None]+v[:,None];M*=np.minimum(1,(D-np.arange(N)/SR)/.06)[:,None]
print('puncak',np.abs(M).max());M=np.tanh(M*1.05)/1.05;wavfile.write('film/mix-all.wav',SR,(np.clip(M,-1,1)*32767).astype('int16'));json.dump(sorted(used),open('film/used-all.json','w'))
db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);K=json.load(open('film/kata2.json'));s=0
for i,(a,b,t) in enumerate(K):
    if t[-1] in '.?!':
        q=slice(int(K[s][0]*SR),int(b*SR));print(f"{K[s][0]:6.2f} suara {db(v[q]):.0f} efek {db((F*duck[:,None])[q]):.0f}  {' '.join(x[2] for x in K[s:i+1])}");s=i+1
