import os,numpy as np,subprocess,glob,json
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
_w=json.load(open('film/warp.json'));_m=np.array(_w['m']);_g=np.arange(len(_m))*_w['step'];IV=lambda o:float(o if o<=0 else np.interp(o,_m,_g))  # old film time -> new film time
SR=48000;D=IV(11.94);N=int(SR*D);OC=glob.glob(os.environ.get('SND','bunyi-lama')+'/mos/**/ogg',recursive=True)[0];ES=os.environ.get('SND','bunyi-lama')+'/esc/audio';used={}
def src(n):return f'{OC}/{n}.ogg' if '_' in n else glob.glob(f'{ES}/{n}*.wav')[0]
C={}
def load(n,p=1.0,a=0,b=None):
    k=(n,p,a,b)
    if k not in C:
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',src(n),'-af',f'asetrate={{}}'.format('48000') if 0 else 'anull','-f','f32le','-ac','1','-ar',str(int(SR/p)),'-'],capture_output=True).stdout,'f4').copy();x=x[int(a/p*SR):int(b/p*SR) if b else None];C[k]=x;used[n]=1
    return C[k]
FX=np.zeros((N,2))
def put(n,t,db,pan=0,p=1.0,a=0,b=None,fi=.003,fo=.03,f=None):
    x=load(n,p,a,b).astype(float).copy();x/=np.abs(x).max()+1e-9
    if f:x=sosfilt(butter(2,f[1],f[0],fs=SR,output='sos'),x)
    m=len(x);i=int(fi*SR);o=min(int(fo*SR),m//2);x[:i]*=np.linspace(0,1,i);x[-o:]*=np.linspace(1,0,o)
    s=int(IV(t)*SR);k=max(0,-s);s=max(0,s);x=x[k:k+N-s];g=10**(db/20);an=(pan+1)*np.pi/4;FX[s:s+len(x),0]+=x*g*np.cos(an)*1.414;FX[s:s+len(x),1]+=x*g*np.sin(an)*1.414
OFF=0.0;W=(0,99)
def P(n,t,db,pan=0,**k):
    if W[0]<=t<=W[1]:put(n,t-OFF,db,pan,**k)
HT=4.155
put('AMBSea_BeachWavesStonesBirds_LOOP_01',0,-29,0,a=3,b=3+D,fi=.02,fo=.1)
# a. throttle, drill through the box, the slide
put('VEHCar_CarEngineHigh_LOOP_01',0,-14,0,p=1.75,b=.82,fo=.30);put('3-119455',.75,-19,.1,p=1.35,a=.2,b=1.3,fi=.25,fo=.25);put('SWSH_Swoosh_OS_05',0,-14,.3,a=.05)
put('TOOLPowr_PowerTool_OS_03',0,-10,.15,a=.12,b=.30,fi=.01,fo=.05);put('PAPRImpt_PaperBallDrop_OS_01',.17,-7,.1,p=.8);put('PAPRHndl_PaperCrumple_OS_01',.18,-15,0,a=.33,b=.62)
put('TOOLPowr_PowerTool_OS_03',.43,-10,.15,a=.72,b=.98,fo=.06);put('PAPRImpt_PaperBallDrop_OS_01',.59,-7,.1,p=.85);put('PAPRHndl_PaperCrumple_OS_01',.60,-16,0,a=.33,b=.62)
put('WOODImpt_LargeWoodDrop_OS_01',.345,-12);put('METLFric_ScratchCreepy_OS_02',.47,-15,.1,p=1.55,a=.12,b=1.10,fo=.18,f=('high',700));put('VEHCar_CarEngineHigh_LOOP_01',.47,-20,p=.8,b=.55,fo=.3,f=('high',900));put('FEETHmn_ShoeConcreteLand_OS_02',1.10,-9);put('CERMImpt_CeramicSmallImpact_OS_01',.66,-18,-.5);put('VOXMale_Male01Hurt_OS_03',.60,-17,-.5);put('4-232495',.30,-17,.2,a=.0,b=.72,p=1.15)
# b. throw, peek
OFF=.80;W=(1.92,3.02)
P('TOOLPowr_PowerTool_OS_03',1.12,-15,-.2,a=.10,b=.50,fo=.06);P('TOOLPowr_PowerTool_OS_03',1.60,-15,-.2,a=.74,b=1.06,fo=.06)
for t in(1.235,1.685):P('PAPRImpt_PaperBallDrop_OS_01',t,-9,-.1,p=.8);P('PAPRHndl_PaperCrumple_OS_01',t,-17,0,a=.33,b=.62)
P('SWSH_Swoosh_OS_01',1.93,-12,-.4);P('PAPRHndl_BookPageTurns_OS_01',2.04,-19,0,a=.33,b=.60);P('WHSH_WhooshSmall_OS_01',2.05,-14,.4);P('4-232495',2.08,-19,.3,a=.88,b=1.3,p=1.2);P('METLImpt_MetalObjDrop_OS_04',2.43,-11,-.5,b=.7);P('VOXMale_Male01Hurt_OS_01',2.46,-15,-.5);P('FEETHmn_ShoeConcreteRun_OS_03',2.41,-15);P('METLImpt_MetalObjDrop_OS_02',2.86,-21,-.5)
# c. jump, splash, laughter
OFF=.80;W=(2.80,6.00)
P('FEETHmn_ShoeConcreteRun_OS_01',2.84,-13);P('FEETHmn_ShoeConcreteRun_OS_04',2.95,-11);P('FEETHmn_ShoeConcreteLand_OS_01',3.03,-10);P('SWSH_Swoosh_OS_02',2.98,-9);P('4-232495',3.14,-18,-.3,a=1.8,b=2.85,p=1.2,fo=.1);P('VOXFem_Female01Hurt_OS_02',3.10,-20,.4)
hs=HT;P('3-164593',hs-.13,-4,.1,b=.75,fo=.2);P('3-164594',hs-.12,-6,-.2,b=.75,p=.8,fo=.2);P('5-241846',hs+.05,-8,.2,a=3.20,b=3.9,p=.85,fo=.2);P('FGHTImpt_Kick_OS_05',hs-.02,-6,0,p=.55);P('WATRPlmb_ToiletFlushEuropean_OS_01',hs+.05,-15,0,a=.45,b=1.75,fo=.6,fi=.05);P('3-164595',hs+.42,-10,.2,b=1.0,fo=.4);P('3-164592',hs+.75,-13,-.3,b=.45)
P('WHSH_WhooshMedium_OS_02',4.25,-14,.1);P('BIRDFowl_Chicken_OS_01',4.28,-17,0,a=2.70,b=3.2,p=1.25)
LG=json.load(open('film/laughs.json'))
P('VOXLaff_Female01Laugh_OS_02',4.72,-14,.45);P('VOXLaff_Female02Laugh_OS_03',4.86,-15,-.5,p=1.12);P('VOXLaff_Male02Laugh_OS_01',4.88,-14,.25,p=1.12);P('VOXLaff_EvilLaugh_OS_01',4.90,-11,-.2,b=.98,fo=.18);P('WOODImpt_LargeWoodDrop_OS_01',5.26,-13,.3);P('METLImpt_MetalHitSurface_OS_01',5.20,-17,-.2,p=1.3);P('BIRDFowl_Chicken_OS_01',5.24,-19,-.2,a=2.75,b=3.1,p=1.15)
P('SWSH_Swoosh_OS_04',5.88,-14);P('4-232495',6.24,-22,-.2,a=.1,b=.45,p=1.25)
P('VOXLaff_Female01Laugh_OS_03',7.40,-17,.5);P('VOXLaff_Female02Laugh_OS_02',7.50,-18,-.5,p=1.12);P('VOXLaff_Male02Laugh_OS_03',7.62,-17,.3,p=1.12)
# d. the bets
OFF=2.98;W=(7.9,10.6)
P('SWSH_Swoosh_OS_06',7.98,-15)
for i,t in enumerate((8.23,8.65,9.28)):P(f'FGHTImpt_Kick_OS_0{[1,2,4][i]}',t-.03,-8,[-.4,.4,-.4][i],p=.8);P('PAPRImpt_PaperBallDrop_OS_01',t,-13,[-.4,.4,-.4][i]);P('OBJCoin_CoinDrop_OS_01',t+.03,-17,.1)
P('DOORMetl_HatchClose_OS_01',8.98-.12,-8,.2,p=.9);P('METLImpt_MetalHitSurface_OS_03',8.98,-13,.2);P('WHSH_WhooshSmall_OS_03',9.66,-13);P('PAPRHndl_BookPageTurns_OS_01',9.72,-14,0,a=.33,b=1.3,fo=.4,p=1.2);P('UIMisc_BelltreeUp_OS_01',9.70,-21,0,a=.2,b=1.2,fo=.5);P('VOXLaff_Male01Laugh_OS_01',9.62,-17,-.4,p=.85);P('VOXLaff_Female01Laugh_OS_03',9.62,-19,.4);P('VOXLaff_Female02Laugh_OS_02',9.66,-19,-.1,p=1.12);P('5-221568',9.72,-24,0,b=1.0,fo=.5)
# e. he shouts at the water
OFF=-1.60;W=(5.86,8.24)
P('FEETHmn_ShoeConcreteRun_OS_01',2.84,-13);P('FEETHmn_ShoeConcreteRun_OS_04',2.95,-11);P('FEETHmn_ShoeConcreteLand_OS_01',3.03,-10);P('SWSH_Swoosh_OS_02',2.98,-9);P('4-232495',3.14,-18,-.3,a=1.8,b=2.85,p=1.2,fo=.1);P('VOXFem_Female01Hurt_OS_02',3.10,-20,.4)
hs=HT;P('3-164593',hs-.13,-4,.1,b=.75,fo=.2);P('3-164594',hs-.12,-6,-.2,b=.75,p=.8,fo=.2);P('5-241846',hs+.05,-8,.2,a=3.20,b=3.9,p=.85,fo=.2);P('FGHTImpt_Kick_OS_05',hs-.02,-6,0,p=.55);P('WATRPlmb_ToiletFlushEuropean_OS_01',hs+.05,-15,0,a=.45,b=1.75,fo=.6,fi=.05);P('3-164595',hs+.42,-10,.2,b=1.0,fo=.4);P('3-164592',hs+.75,-13,-.3,b=.45)
P('WHSH_WhooshMedium_OS_02',4.25,-14,.1);P('BIRDFowl_Chicken_OS_01',4.28,-17,0,a=2.70,b=3.2,p=1.25)
LG=json.load(open('film/laughs.json'))
P('VOXLaff_Female01Laugh_OS_02',4.72,-14,.45);P('VOXLaff_Female02Laugh_OS_03',4.86,-15,-.5,p=1.12);P('VOXLaff_Male02Laugh_OS_01',4.88,-14,.25,p=1.12);P('VOXLaff_EvilLaugh_OS_01',4.90,-11,-.2,b=.98,fo=.18);P('WOODImpt_LargeWoodDrop_OS_01',5.26,-13,.3);P('METLImpt_MetalHitSurface_OS_01',5.20,-17,-.2,p=1.3);P('BIRDFowl_Chicken_OS_01',5.24,-19,-.2,a=2.75,b=3.1,p=1.15)
P('SWSH_Swoosh_OS_04',5.88,-14);P('4-232495',6.24,-22,-.2,a=.1,b=.45,p=1.25)
P('VOXLaff_Female01Laugh_OS_03',7.40,-17,.5);P('VOXLaff_Female02Laugh_OS_02',7.50,-18,-.5,p=1.12);P('VOXLaff_Male02Laugh_OS_03',7.62,-17,.3,p=1.12)
# f. up he comes
OFF=.81;W=(10.3,12.75)
P('WATRBubl_WaterBubbles_LOOP_01',10.34,-14,0,a=.4,b=.95,fi=.1,fo=.2);P('3-164595',10.50,-9,0,b=.9,fo=.3,p=1.1);P('3-164592',10.56,-10,.1,b=.45);P('VOXFem_Female01Hurt_OS_03',10.58,-16,.4);P('VOXMale_Male01Hurt_OS_03',10.57,-16,-.2,p=.85)
P('WHSH_WhooshSmall_OS_02',11.05,-12,.3);P('3-164592',11.08,-12,.3,b=.4,p=1.2);P('UIMisc_BelltreeUp_OS_01',11.12,-20,.3,a=.25,b=1.0,fo=.4);P('PLASImpt_PlasticObjDrop_OS_01',11.92,-16,-.4,p=1.2);P('MUSCStngr_BanjoHumorous_OS_02',11.86,-13,0,b=.90,fo=.05);P('WATRBubl_WaterBubbles_LOOP_01',12.20,-13,-.1,a=1.1,b=1.65,fi=.08,fo=.1)
np.save('film/fx-hook.npy',FX*.80);json.dump(sorted(used),open('film/used-hook.json','w'))
