# alat/bunyi.py bunyi.json suara.wav durasi hasil.wav : pasang efek Epidemic di bawah suara (dipakai mulai episode 2)
# bunyi.json = [{"id":"56","t":23.59,"db":-8,"pan":0,"p":1.0,"a":0,"b":1.2,"kata":1}, ...]
#   id = nomor di musik/efek-epidemic.json (file: musik/sfx_hq/56_*.wav atau musik/sfx/p56.mp3) | t = detik PUNCAK bunyinya jatuh | db = puncak dibanding suara penuh
#   p = nada | a,b = potongan file yang dipakai | tetap = 1 buat bunyi yang gak boleh ngalah sama kata (BANG)
import numpy as np,json,sys,glob,subprocess
import scipy.io.wavfile as wf
from scipy.signal import butter,sosfiltfilt
SR=48000;C={}
def muat(i):
    if i not in C:
        q=glob.glob(f'musik/sfx_hq/{i}_*')+glob.glob(f'musik/sfx/p{i}.mp3')
        if not q:sys.exit(f'efek nomor {i} belum diambil dari Epidemic')
        C[i]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',q[0],'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,'f4').astype(float)
    return C[i]
def potong(e):
    x=muat(str(e['id']));x=x[int(e.get('a',0)*SR):int(e['b']*SR) if e.get('b') else None];p=e.get('p',1)
    if p!=1:x=np.interp(np.arange(0,len(x)-1,p),np.arange(len(x)),x)
    x=x/(np.abs(x).max()+1e-9);n=min(len(x)//3,int(.05*SR));x[-n:]*=np.linspace(1,0,n);k=np.convolve(x*x,np.ones(480)/480,'same');return x,int(k.argmax())
def main(cue,suara,dur,out):
    N=int(float(dur)*SR);A=np.zeros((N,2));T=np.zeros((N,2));_,v=wf.read(suara);v=v.astype(float)/32767;v=np.pad(v,(0,max(0,N-len(v))))[:N];v*=10**(-15.5/20)/np.sqrt((v[np.abs(v)>.01]**2).mean())
    for e in json.load(open(cue)):
        x,k=potong(e);s=int(e['t']*SR)-k;x=x[max(0,-s):];s=max(0,s);x=x[:max(0,N-s)];g=10**(e.get('db',-14)/20);w=(e.get('pan',0)+1)*np.pi/4;M=T if e.get('tetap') else A
        M[s:s+len(x),0]+=x*g*np.cos(w)*1.414;M[s:s+len(x),1]+=x*g*np.sin(w)*1.414
    hp=butter(4,350/(SR/2),'high',output='sos');h=int(.12*SR);r=lambda q:np.sqrt(np.convolve(q*q,np.ones(h)/h,'same'))+1e-9;V=r(sosfiltfilt(hp,v));F=r(sosfiltfilt(hp,A.mean(1)))
    g=np.where(V>V.max()*.12,np.clip(V/F*10**(-7/20),10**(-9/20),1),1);w=np.hanning(4801);g=np.convolve(np.pad(g,2400,'edge'),w/w.sum(),'valid')   # efek ngalah 7 dB di bawah kata
    O=A*g[:,None]+T+v[:,None];O=np.tanh(O*1.05)/1.05;wf.write(out,SR,(np.clip(O,-1,1)*32767).astype('int16'));print('jadi',out,'puncak %.2f'%np.abs(O).max())
if __name__=='__main__':main(*sys.argv[1:5])
