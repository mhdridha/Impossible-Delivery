# how loud is what lies under the voice, as a phone speaker plays it (nothing below ~350 Hz)?
import numpy as np,subprocess,sys
from scipy.signal import butter,sosfilt
def rd(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar','24000','-'],capture_output=True).stdout,'f4').astype(float)
hp=butter(4,350/12000,'high',output='sos')
def st(x):
    h=1200;r=np.sqrt(np.add.reduceat(x[:len(x)//h*h]**2,np.arange(0,len(x)//h*h,h))/h);d=20*np.log10(r+1e-7);return d
for f in sys.argv[1:]:
    x=rd(f);a=st(x);b=st(sosfilt(hp,x));v=np.percentile(b,80);print(f"{f.split('/')[-1]:34s} HP: suara {v:5.1f} dB | celah antar kata 5%:{np.percentile(b,5)-v:6.1f} 10%:{np.percentile(b,10)-v:6.1f} 20%:{np.percentile(b,20)-v:6.1f}   (speaker besar 10%:{np.percentile(a,10)-np.percentile(a,80):6.1f})")
