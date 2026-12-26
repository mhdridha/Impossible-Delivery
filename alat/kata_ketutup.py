import numpy as np,json,scipy.io.wavfile as wf
from scipy.signal import butter,sosfiltfilt
SR=48000;hp=butter(4,350/(SR/2),'high',output='sos')
_,o=wf.read(__import__('sys').argv[1]);o=o.astype(float).mean(1)/32767;_,v=wf.read('film/suara/narasi3.wav');v=v.astype(float)/32767;v=np.pad(v,(0,max(0,len(o)-len(v))))[:len(o)]
v*=10**(-15.5/20)/np.sqrt((v[np.abs(v)>.01]**2).mean());_,g=wf.read('film/mix-utuh.wav')
n=o-v*1.02;V=sosfiltfilt(hp,v);N=sosfiltfilt(hp,n);r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);L=[]
for a,b,w in json.load(open('film/peta.json'))['kata']:
    q=slice(int(a*SR),int(b*SR));L.append((r(V[q])-r(N[q]),w,round(a,2)))
L.sort();print([ (round(a,1),w,t) for a,w,t in L[:16]]);print('tengah',np.median([l[0] for l in L]))
