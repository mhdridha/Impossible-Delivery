# Susun rekaman jadi satu narasi. Yang diatur cuma jeda antar kalimat, kecepatan suara gak disentuh.
# Pakai: python alat/susun_suara.py film/suara-ep2 daftar.json hasil.wav waktu.json
# daftar.json: [[sumber, "teks kalimat", jeda_sesudah], ...], urut sesuai naskah. sumber = nama file mp3 tanpa akhiran.
import sys,json,re,subprocess,numpy as np,scipy.io.wavfile as wf
D,daftar,keluar,waktu=sys.argv[1:5];SR=48000;J=json.load(open(daftar))
CL='highpass=f=70,acompressor=threshold=-28dB:ratio=3:attack=4:release=110:makeup=6'
def baca(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',CL,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,'f4').astype(float)
bersih=lambda t:re.sub(r"[^a-z']",'',re.sub(r'\(\d\)','',t.lower()))
X={};W={};S={};pos={}
for s in {r[0] for r in J}:
    X[s]=baca(f'{D}/{s}.mp3');W[s]=[(bersih(w),a,b) for w,a,b in json.load(open(f'{D}/{s}.json')) if w[0]!='<'];pos[s]=0
    n=SR//100;e=np.sqrt((X[s][:len(X[s])//n*n].reshape(-1,n)**2).mean(1));S[s]=20*np.log10(e+1e-9)>20*np.log10(e.max())-36
ref=None;rms=lambda x:np.sqrt((x[np.abs(x)>np.abs(x).max()*.08]**2).mean())
tot=np.zeros(90*SR);T=.05;out=[]
for s,teks,jeda in J:
    k=[bersih(w) for w in re.split(r'[\s-]+',teks) if bersih(w)];i=pos[s];ws=W[s][i:i+len(k)]
    assert [w[0] for w in ws]==k,(s,k,[w[0] for w in ws]);pos[s]+=len(k)
    # batas bunyi beneran: mundur dari awal kata pertama & maju dari kata terakhir sampai ketemu sunyi
    v=S[s];a=int(ws[0][1]*100);lo=int(W[s][i-1][1]*100)+6 if i else 0;hi=int(W[s][i+len(k)][1]*100)+30 if i+len(k)<len(W[s]) else len(v)
    m=min(len(v)-1,int((ws[0][1]+ws[0][2])*50))
    while m<len(v)-1 and not v[m]:m+=1
    p=m
    while p>lo and v[max(0,p-6):p].any():p-=1
    if i and p<=lo:p=int(ws[0][1]*100)   # nyambung tanpa sunyi: potong di batas kata, jangan sampai kata sebelah kebawa
    q=min(len(v)-1,int((ws[-1][1]+ws[-1][2])*50));
    while q>0 and not v[q]:q-=1
    while q<min(hi,len(v)-1) and v[q:q+7].any():q+=1
    if i+len(k)<len(W[s]) and q>=min(hi,len(v)-1):q=int(W[s][i+len(k)][1]*100)
    A,B=p/100,q/100;x=X[s][int(max(0,A-.015)*SR):int((B+.03)*SR)].copy()
    if ref is None:ref=rms(X['lucan'])
    d=20*np.log10(rms(x)/ref);x*=10**(np.clip(-d*(.75 if d<0 else .45),-6,11)/20)
    n=int(.008*SR);x[:n]*=np.linspace(0,1,n);x[-2*n:]*=np.linspace(1,0,2*n);z=max(0,int((T-.015)*SR));tot[z:z+len(x)]+=x
    kata=[w for w in re.split(r'[\s-]+',teks) if bersih(w)]
    for (w,b0,b1),t in zip(ws,kata):out.append([round(T+max(b0,A)-A,3),round(T+min(b1,B)-A,3),t,s])
    print(f'{T:6.2f} {B-A:5.2f} {s:10} {teks}');T+=B-A+jeda
for s in X:assert pos[s]==len(W[s]),(s,pos[s],len(W[s]))
L=T+.3;tot=tot[:int(L*SR)];tot*=.89/np.abs(tot).max();wf.write(keluar,SR,(tot*32767).astype('int16'));json.dump(out,open(waktu,'w'))
print('panjang',round(L,2),'kata',len(out),'kata/dtk',round(len(out)/out[-1][1],2))
