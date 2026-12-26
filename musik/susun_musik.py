# cut each song to the story: runs, stops dead before a BANG, comes back on a bar, goes under water for the explanation, opens up for the ending, stops with the boat
import librosa,numpy as np,json,subprocess,sys,scipy.io.wavfile as wf
from scipy.signal import butter,sosfiltfilt
B='../film/';SR=48000;KW=json.load(open(B+'peta.json'))['kata'];DUR=json.load(open(B+'peta.json'))['dur'];N=int(DUR*SR)
K=lambda w,k=1:[q for q in KW if q[2]==w][k-1]
SONG={'1-kartun':('ES_Pitfall - Arthur Benson.mp3',123.0),'2-funk':('ES_Mr Lollipop - Andreas Dahlback.mp3',111.0),'3-beat':("ES_Don't Funk with Me - Daniel Fridell.mp3",97.0)}
_,mx=wf.read(B+'mix-utuh.wav');mx=mx.astype(float)/32767;mx=np.vstack([mx,np.zeros((max(0,N-len(mx)),2))])[:N]
_,vo=wf.read(B+'suara/narasi3.wav');vo=vo.astype(float)/32767;vo=np.pad(vo,(0,max(0,N-len(vo))))[:N]
e=np.sqrt(np.convolve(vo*vo,np.ones(2400)/2400,'same'));sp=(e>e.max()*.05).astype(float);k=np.ones(int(.22*SR));sp=np.minimum(1,np.convolve(sp,k/len(k)*3,'same'));sp=np.convolve(sp,np.ones(4800)/4800,'same')   # 1 while someone speaks
HP=butter(4,350/(SR/2),'high',output='sos');vh=sosfiltfilt(HP,vo);act_v=np.sqrt((vh[sp>.9]**2).mean())*10**(-15.5/20)/np.sqrt((vo[np.abs(vo)>.01]**2).mean())   # the voice as a phone speaker gives it
UNDER,GAP=float(sys.argv[1]) if len(sys.argv)>1 else 12,float(sys.argv[2]) if len(sys.argv)>2 else 7
for name,(f,bpm) in SONG.items():
    y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,'f4').reshape(-1,2).astype(float);m=librosa.resample(y.mean(1).astype('f4'),orig_sr=SR,target_sr=22050)
    _,bt=librosa.beat.beat_track(y=m,sr=22050,start_bpm=bpm,tightness=300,units='time');bt=np.array(bt)
    # bar line: the beat of four with the most low end
    S=np.abs(librosa.stft(m,hop_length=256));lo=S[:12].sum(0);tl=librosa.frames_to_time(np.arange(S.shape[1]),sr=22050,hop_length=256);lb=np.array([lo[(tl>=b-.02)&(tl<b+.10)].max() for b in bt[:-1]]);ph=int(np.argmax([lb[i::4].mean() for i in range(4)]));bar=bt[ph::4]
    r=librosa.feature.rms(y=m,hop_length=512)[0];tr=librosa.frames_to_time(np.arange(len(r)),sr=22050,hop_length=512);en=lambda a,b:20*np.log10(r[(tr>=a)&(tr<b)].mean()+1e-6)
    beat=float(np.median(np.diff(bt)));last=len(m)/22050-3
    def best(L,want,avoid=()):   # bar whose next L seconds have the wanted strength and a strong first bar
        c=[b for b in bar if b+L<last and b>.0];E=np.array([en(b,b+L) for b in c]);F=np.array([en(b,b+2*beat) for b in c]);H=np.array([min(en(b+o,b+o+1.4) for o in np.arange(0,max(.1,L-1.4),.7)) for b in c]);q=np.abs(E-np.percentile(E,want))+.6*np.maximum(0,E-F)+1.2*np.maximum(0,E-H-7);q=q+np.array([6 if any(abs(b-a)<4 for a in avoid) else 0 for b in c]);return float(c[int(np.argmin(q))])
    T1=K('then',2)[0];R1=K('five',2)[0]-.02;T3=K('bang',3)[0]-.05;R3=K("worlds",1)[0]-.02 if any(q[2]=='worlds' for q in KW) else K("world's",1)[0]-.02;W=K('wait')[0]-.02;R4=K('cardboard')[0]-.04;X=K('you',2)[0];Z=K('so',5)[0] if len([q for q in KW if q[2]=='so'])>=5 else K('finally')[0]-.7;Z=K('finally')[0]-.62;END=K('boat')[1]+.10
    s1=best(T1,72);n1=float(beat*np.floor(T1/beat));s2=best(T3-R1,80,(s1,));s3=best(W-R3,95,(s2,));s4=best(Z-R4,35);s5=best(END-Z,97)
    # last downbeat lands exactly with the end of the last word
    tgt=min(bar,key=lambda b:abs(b-s5-(END-Z)));s5=float(tgt-(END-Z))
    P=[(0,n1,s1),(R1,R1+beat*np.floor((T3-R1)/beat),s2),(R3,W,s3),(R4,Z,s4),(Z,END+.75,s5)];M=np.zeros((N,2));act=np.zeros(N)
    for i,(a,b,s) in enumerate(P):
        L=int((b-a)*SR);x=y[int(s*SR):int(s*SR)+L].copy();L=len(x)
        if i==3:x=sosfiltfilt(butter(3,1700/(SR/2),output='sos'),x,axis=0)
        x=x-.45*sosfiltfilt(butter(2,130/(SR/2),output='sos'),x,axis=0)
        act_r=np.sqrt((sosfiltfilt(HP,x,axis=0)**2).mean());x/=act_r;fi=int((.012 if i<3 else .10)*SR);fo=int({0:.16,1:.05,2:.05,3:.10,4:.70}[i]*SR);x[:fi]*=np.linspace(0,1,fi)[:,None];x[-fo:]*=(np.linspace(1,0,fo)**1.6)[:,None];A=int(a*SR);x=x[:N-A];M[A:A+len(x)]+=x
    # quieter under words, up in the gaps; a dip for the second bang
    g=act_v*(10**(-UNDER/20)*sp+10**(-GAP/20)*(1-sp));b2=K('bang',2)[0];t=np.arange(N)/SR;g*=1-.85*np.clip(1-np.abs(t-b2-.25)/.42,0,1)**.5;M*=g[:,None]
    mh=sosfiltfilt(HP,M.mean(1));sv=10**(-15.5/20)/np.sqrt((vo[np.abs(vo)>.01]**2).mean());dB=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);w=np.ones(N)
    for a_,b_,_w in KW:   # single soft words the song would swallow
        q_=slice(int(a_*SR),int(b_*SR));z=dB(vh[q_]*sv)-dB(mh[q_])-6.5
        if z<0:w[max(0,q_.start-2400):q_.stop+2400]=np.minimum(w[max(0,q_.start-2400):q_.stop+2400],10**(max(z,-6)/20))
    h_=np.hanning(5761);w=np.convolve(np.pad(w,2880,'edge'),h_/h_.sum(),'valid');M*=w[:,None];O=mx+M;O=np.tanh(O*1.02)/1.02
    wf.write(f'hasil_{name}.wav',SR,(np.clip(O,-1,1)*32767).astype('int16'));wf.write(f'musiksaja_{name}.wav',SR,(np.clip(M*3,-1,1)*32767).astype('int16'))
    q=sp>.9;mh=sosfiltfilt(HP,M.mean(1));print(name,'di speaker HP: musik %.1f dB di bawah suara pas ngomong, %.1f dB pas jeda'%(20*np.log10(act_v/np.sqrt((mh[q]**2).mean())),20*np.log10(act_v/np.sqrt((mh[(sp<.3)&(np.abs(M[:,0])>0)]**2).mean()))),'puncak campuran %.2f'%np.abs(mx+M).max())
