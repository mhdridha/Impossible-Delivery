# sound for the new cut: old effects follow their scene to its new place, new scenes get their own, voices on top
import re,json,sys,numpy as np
sys.path.insert(0,'film');import ep
PT=json.load(open('film/peta.json'));SG={q['n']:q for q in PT['seg']};DUR=PT['dur'];KW=PT['kata']
K=lambda w,k=1:[q[0] for q in KW if q[2]==w][k-1]
def INV(n):
    q=SG[n];m=np.maximum.accumulate(np.array(q['m'])+np.arange(len(q['m']))*1e-7);g=q['t0']+np.arange(len(m))/30
    return lambda o:float(np.interp(o,m,g,left=-99,right=-99))
IH=[(n,INV(n)) for n in 'abcdef'];IR=[(n,INV(n)) for n in ('B','Q','C','D','E','F','G')]
def hook_t(o):
    if o<=0:return max(0,o)
    for n,f in IH:
        t=f(o)
        if SG[n]['a']-.12<=t<=SG[n]['b']+.02:return t
def rest_t(o):
    for n,f in IR:
        t=f(o)
        if SG[n]['a']-.10<=t<=SG[n]['b']-.02:return t
# ---- opening
s=open('film/mix_hook.py').read();s=re.sub(r"_w=json.*?new film time\n","IV=hook_t\n",s,flags=re.S).replace("D=IV(11.94)","D=SG['f']['b']+.05").replace("s=int(IV(t)*SR)","tt=IV(t)\n    if tt is None:return\n    s=int(tt*SR)").replace("FX*.80","FX").replace("film/used-hook.json","/tmp/uh.json").replace("film/fx-hook.npy","/tmp/fxh.npy");s=s.replace("x/=np.abs(x).max()+1e-9","x=ep.get(n,p,x,0)");exec(s,globals());HK=np.load('/tmp/fxh.npy')
# ---- the rest
s=open('film/mix_all.py').read();i=s.index("_,v=wavfile.read");s=s[:i];s=re.sub(r"_w=json.*?new film time\n","IV=rest_t\n",s,flags=re.S).replace("D=_w['dur']","D=DUR").replace("s=int(IV(t+OFF)*SR)","tt=IV(t+OFF) if not NEW else t\n    if tt is None or tt<-1:return\n    s=int(tt*SR)")
s=re.sub(r"L=lambda a,b:.*\n","L=lambda a,b:b-a\n",s);s=re.sub(r"\nW=lambda.*\n","\nW=lambda *a,**k:None\n",s);s=re.sub(r"AIR=lambda.*\n","AIR=lambda *a,**k:None\n",s);s=s.replace("x/=np.abs(x).max()+1e-9","x=ep.get(n,p,x,loop)").replace('def src(n):return','def src(n):\n    n="METLImpt_BucketDrop_OS_01" if n=="REMUK" else n\n    return');NEW=False;exec(s,globals());NEW=True
# ---- beds
def bed(n,t0,t1,db,**k):P(n,t0,db,0,loop=t1-t0,fi=.10,fo=.12,**k)
A=lambda n:SG[n]['a'];Z=lambda n:SG[n]['b']
for a,b in((A('x'),Z('x')-.35),(A('n1'),Z('n1')),(A('n2'),Z('n3')),(A('n4'),Z('n5')),(A('D'),Z('D')),(A('n6'),DUR)):bed('AMBSea_BeachWavesStonesBirds_LOOP_01',a,b,-28,a=3)
for a,b,d in((Z('x')-.15,A('n1'),-21),(A('m1'),Z('m1'),-21),(A('m2'),Z('m2'),-21),(A('Q'),Z('C'),-22),(A('E'),Z('G'),-22)):bed('WATRBubl_WaterBubbles_LOOP_01',a,b,d,p=.7,f=('low',700))
# ---- "You see, his rival already has a better box..."
x=A('x');P('WHSH_WhooshMedium_OS_02',x+.02,-12,-.4,p=.85);P('SWSH_Swoosh_OS_01',x+.42,-15,.2);P('METLImpt_MetalObjDrop_OS_02',x+.84,-19,p=.9);so=K('solid');P('METLImpt_MetalHitSurface_OS_01',so+.04,-13,.1);P('METLImpt_MetalHitSurface_OS_03',so+.52,-15,.1);P('SWSH_Swoosh_OS_02',K('airtight')-.05,-18,.3);P('OBJLug_CaseClose_OS_01',K('airtight')+.10,-14);P('OBJCoin_CoinDrop_OS_01',K('five')+.14,-20,.2,p=1.1,b=.7,fo=.2)
S0=K('so');P('UIMisc_BelltreeUp_OS_01',S0-.95,-19,a=.2,b=1.3,fo=.4);P('WHSH_WhooshMedium_OS_01',S0-.40,-12,p=.7);P('3-164595',S0+.10,-9,b=1.2,fo=.5);P('WATRBubl_WaterBubbles_LOOP_01',S0+.12,-13,.1,a=.3,b=1.9,fi=.05,fo=.7);P('SWSH_Swoosh_OS_06',S0+.50,-17,p=.7)
def BANG(t,p=1.0):
    P('REMUK',t-.03,-10,b=1.2,fo=.5)
    P('METLImpt_BucketDrop_OS_01',t,-5,p=.62*p,b=1.3,fo=.5);P('FGHTImpt_Kick_OS_05',t,-6,p=.55*p);P('3-164592',t,-7,p=.6*p,b=.9,fo=.4);P('METLFric_ScratchCreepy_OS_01',t+.03,-15,p=.8*p,b=.7,fo=.3);P('WATRBubl_WaterBubbles_LOOP_01',t+.10,-13,a=.5,b=1.7,fi=.05,fo=.6)
# ---- 20.7 - 32.9: one sound for every new camera move
_P=P;_q=SG['B'];_dt=lambda x:float(np.interp(x,_q['d'],_q['t0']+np.arange(len(_q['d']))/30))
P=lambda n,t,*a,**k:_P(n,_dt(t),*a,**k)
P('WHSH_WhooshMedium_OS_01',20.72,-13,p=.55,b=1.3,fo=.4);P('WHSH_WhooshSmall_OS_02',21.42,-15,.3,p=.7);P('OBJLug_CaseClose_OS_01',22.18,-17,p=1.3,b=.3,fo=.1);P('DOORMetl_HatchClose_OS_01',22.40,-11,p=.62,b=.9,fo=.3)
P('VOXLaff_EvilLaugh_OS_02',22.92,-19,p=.42,b=1.1,fo=.3,f=('low',900));P('METLFric_ScratchCreepy_OS_02',22.95,-22,p=.5,b=.9,fo=.3)
P('WHSH_WhooshSmall_OS_03',23.95,-13,p=.8);P('WOODImpt_LargeWoodDrop_OS_01',24.10,-5,p=.75);P('OBJLug_CaseClose_OS_01',24.10,-8,p=.7);P('FGHTImpt_Kick_OS_05',24.11,-9,p=.55)
for i in range(6):P('3-164592',26.06+.075*i,-17,-.6+.24*i,b=.25,p=1.9+.12*(i%3))
P('WHSH_WhooshMedium_OS_02',26.46,-11,p=.9,b=.45,fo=.06)
for i in range(3):P(f'SWSH_Swoosh_OS_0{i+2}',27.02+.20*i,-15-i,(-.5,.5)[i%2],p=.75)
P('WHSH_WhooshSmall_OS_01',28.62,-15,.4,p=.7);P('WHSH_WhooshSmall_OS_03',29.24,-15,.3,p=.7);P('METLFric_ScratchCreepy_OS_01',29.55,-20,-.1,p=1.1,b=.6,fo=.2);P('SWSH_Swoosh_OS_05',30.52,-12,.4,p=.8);P('WHSH_WhooshSmall_OS_02',31.02,-15,-.4,p=.8)
P('WHSH_WhooshMedium_OS_03',32.32,-10,p=.8,b=.62,fo=.12);bed('AMBSea_BeachWavesStonesBirds_LOOP_01',32.52,32.90,-30,a=3);P=_P
# ---- the dock boss: hen, smash down to his face, card punched full of holes, down to the ground
X_=K('extra')
P('WHSH_WhooshMedium_OS_02',K('hey')-.10,-13,p=1.1,b=.4,fo=.1)
for i,o in enumerate((.02,.20,.42,.55,.70,.86)):P('PAPRImpt_PaperBallDrop_OS_01',X_+o-.01,-8-i*.4,(-.3,.3)[i%2],p=.9+.09*i);P('PAPRHndl_PaperCrumple_OS_01',X_+o,-17,(-.3,.3)[i%2],p=1.5+.1*i,a=.33,b=.46,fo=.05)
P('WHSH_WhooshSmall_OS_03',K('hold')-.20,-12,p=.8);P('SWSH_Swoosh_OS_05',K('hold')+.02,-14,p=.7)
# ---- one lap round the rival, knuckles on steel, the lid, up from the ground
P('WHSH_WhooshMedium_OS_03',A('x')+.80,-12,-.5,p=.75,b=1.5,fo=.4);P('WHSH_WhooshSmall_OS_01',A('x')+1.22,-15,-.3,p=.7);P('SWSH_Swoosh_OS_06',A('x')+2.02,-14,.4,p=.75)
for o in(.03,.51):P('METLImpt_MetalHitSurface_OS_01',K('solid')+o,-10,.1,p=.8);P('METLImpt_BucketDrop_OS_01',K('solid')+o,-17,.1,p=1.2,b=.5,fo=.25)
P('DOORMetl_HatchClose_OS_01',K('airtight')+.36,-7,p=.9,b=.9,fo=.3);P('WHSH_WhooshSmall_OS_02',K('five')-.08,-13,p=.7,b=.6)
# ---- into the board: grab, through the hole, down the flute, out
P('SWSH_Swoosh_OS_01',K('wait')+.02,-12,.3,p=.9);P('WHSH_WhooshSmall_OS_01',K('cardboard')-.32,-12,p=.9);P('PAPRHndl_PaperCrumple_OS_01',K('cardboard')-.04,-14,p=.7,a=.3,b=.8,fo=.2)
P('WHSH_WhooshMedium_OS_01',K('cardboard')+.25,-10,p=.8,b=.95,fo=.15);P('WATRBubl_WaterBubbles_LOOP_01',K('cardboard')+.05,-14,a=.4,b=1.5,fi=.1,fo=.2);P('3-164595',A('C')-.10,-13,b=.7,fo=.3,p=1.1)
P('REMUK',K('bang',1)-.03,-8,b=1.3,fo=.5)
# ---- five thousand
n=A('n1');P('WHSH_WhooshMedium_OS_03',n+.02,-13);P('WOODImpt_LargeWoodDrop_OS_01',n+.41,-6,p=.8);P('FGHTImpt_Kick_OS_05',n+.41,-8,p=.6);P('METLImpt_MetalObjDrop_OS_04',n+.43,-15,p=.7,b=.6);P('TOONBoing_BounceCartoony_OS_01',n+.86,-16,p=1.1);P('OBJCoin_CoinDrop_OS_01',K('five',3)+.12,-18,.3,b=.8,fo=.2);P('VOXLaff_Male02Laugh_OS_01',n+1.55,-22,-.4,b=.6,fo=.2)
P('3-164593',A('m1'),-14,b=.6,fo=.3);BANG(K('bang',2),.92)
n=A('n2');P('SWSH_Swoosh_OS_04',n+.01,-16);P('METLImpt_MetalObjDrop_OS_04',n+.15,-7,p=.8);P('METLImpt_BucketDrop_OS_01',n+.15,-11,p=1.1,b=.9,fo=.3);P('PAPRHndl_BookPageTurns_OS_01',n+.62,-17,.3)
n=A('n3');P('METLFric_ScratchCreepyReverb_OS_01',n+.02,-17,.2,p=.8,b=1.2,fo=.3);P('WHSH_WhooshMedium_OS_01',n+.55,-14,p=.6);P('METLImpt_MetalHitSurface_OS_03',n+.95,-17,p=.6)
n=A('m2');P('3-164595',n,-11,b=.9,fo=.4,p=.8);b3=K('bang',3);P('WHSH_WhooshMedium_OS_02',b3-.36,-13,p=.45);BANG(b3,.72)
n=A('n4');HT=K('frisbee')-n+.26
for i in range(7):P(f'SWSH_Swoosh_OS_0{i%6+1}',n+.04+i*HT/7.2,-15+i*.5,-.5+i*.15,p=1.25-.04*i)
P('VOXMale_Male01Hurt_OS_01',n+.45,-19,-.3);P('METLImpt_MetalObjDrop_OS_04',n+HT,-5,.4,p=.65);P('METLImpt_BucketDrop_OS_01',n+HT+.02,-9,.4,p=.8);P('TOONBoing_BounceCartoony_OS_03',n+HT+.06,-16,.4)
n=A('n5');nm=K('names')
for i in range(6):P('OBJCoin_CoinDrop_OS_01',n+.05+i*.30,-19,-.5+i*.2,p=.95+.07*i,b=.6,fo=.2)
P('VOXLaff_Female01Laugh_OS_03',n+.40,-17,b=1.2,fo=.2);P('PAPRHndl_BookPageTurns_OS_01',n+1.1,-19,.3);P('SWSH_Swoosh_OS_03',nm-.10,-13,p=.8);P('WATRLap_WaterLapping_LOOP_01',nm,-19,loop=Z('n5')-nm,fi=.1,fo=.15);P('UIMisc_BelltreeUp_OS_01',K('pancake',3)+.02,-19,a=.25,b=1.0,fo=.3)
# ---- the boat
n=A('n6');e=K('finally')+.05;h=[q[0] for q in KW if q[2]=='holes'][-1]-.04;tw=K('twelve');bo=K('boat');P('UIMisc_BelltreeUp_OS_01',e,-15,a=.25,b=1.1,fo=.4);P('TOONBoing_BounceCartoony_OS_04',e+.02,-19,p=1.2)
for i,t in enumerate((h-.02,h+.32,h+.62)):P('TOOLPowr_PowerTool_OS_03',t,-15,p=1.15+.08*i,b=.26,fo=.05)
for i in range(3):P('3-164595',h+.12+.30*i,-15,.1*i,p=1.3,b=.8,fo=.4)
P('TOOLPowr_PowerTool_OS_03',h+.93,-15,p=1.4,b=.6,fo=.06);P('WATRPlmb_ToiletFlushEuropean_OS_01',tw+.10,-14,p=.9,a=.4,b=2.4,fi=.2,fo=.4);P('3-164595',tw-.10,-12,b=1.4,fo=.6,p=.9);P('METLFric_ScratchCreepy_OS_02',tw+.25,-18,p=.55,b=1.0,fo=.4);P('VOXLaff_Male02Laugh_OS_01',tw+.35,-19,-.5,b=1.0,fo=.2);P('VOXLaff_Female01Laugh_OS_02',tw+.55,-20,-.2,b=1.1,fo=.2)
P('WATRBubl_WaterBubbles_LOOP_01',bo-.1,-12,a=.3,b=1.5,fi=.1,fo=.3);P('3-164592',bo+.35,-10,b=.7,fo=.3,p=.8);P('WATRBubl_WaterBubbles_LOOP_01',bo+.75,-13,a=2.0,b=2.6,p=1.3,fi=.03,fo=.1);P('MUSCStngr_LossMallet_OS_01',tw+.55,-19)
# ---- together
FXA=FX.copy();m=min(len(HK),len(FXA));FXA[:m]+=HK[:m];FXA*=.62
_,v=wavfile.read('film/suara/narasi3.wav');v=v.astype(float)/32767;v=np.pad(v,(0,max(0,N-len(v))))[:N];r=lambda x:np.sqrt((x[np.abs(x)>.01]**2).mean());v*=10**(-15.5/20)/r(v)
env=np.sqrt(np.convolve(v*v,np.ones(4800)/4800,'same'));duck=1-.45*np.clip(env/env.max()*2.2,0,1);
# a word always wins from an effect on a phone speaker (the BANGs and the crunch are the effect)
from scipy.signal import butter as _b,sosfiltfilt as _s
_h=_b(4,350/(SR/2),'high',output='sos');_V=_s(_h,v);_F=_s(_h,(FXA*duck[:,None]).mean(1));_g=np.ones(N);_r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
for a_,b_,w_ in KW:
    if w_ in('bang','crunch'):continue
    q_=slice(int(a_*SR),int(b_*SR));z_=_r(_V[q_])-_r(_F[q_])-7
    if z_<0:_g[max(0,q_.start-1200):q_.stop+600]=np.minimum(_g[max(0,q_.start-1200):q_.stop+600],10**(max(z_,-9)/20));print('  pelan',w_,round(a_,2),round(z_,1))
duck*=np.convolve(np.pad(_g,1200,'edge'),np.hanning(2401)/np.hanning(2401).sum(),'valid')
M=FXA*duck[:,None]+v[:,None];M*=np.minimum(1,(D-np.arange(N)/SR)/.08)[:,None];print('puncak',np.abs(M).max());M=np.tanh(M*1.05)/1.05
wavfile.write('film/mix-utuh.wav',SR,(np.clip(M,-1,1)*32767).astype('int16'));json.dump({str(k):v for k,v in sorted(ep.USED.items()) if v},open('film/used-epidemic.json','w'))
db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);W3=json.load(open('film/kata3.json'));s0=0
for i,(a,b,t,_s) in enumerate(W3):
    if t[-1] in '.?!':
        q=slice(int(W3[s0][0]*SR),int(b*SR));print(f"{W3[s0][0]:6.2f} suara {db(v[q]):.0f} efek {db((FXA*duck[:,None])[q]):.0f}  {' '.join(w[2] for w in W3[s0:i+1])}");s0=i+1
