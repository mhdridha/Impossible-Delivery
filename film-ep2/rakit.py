# gambar bergerak + tulisan + suara = satu video utuh. python film-ep2/rakit.py out/k1 suara.mp3 hasil.mp4 [lebar]
import cv2,json,sys,subprocess,re,os,numpy as np
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,'film');import grade
D,A,O=sys.argv[1:4];W=int(sys.argv[4]) if len(sys.argv)>4 else 720;H=W*16//9;Z=W/720;FPS=30
K=json.load(open('film/suara-ep2/kata.json'));T=sorted(((a,b,n) for n,(a,b) in json.load(open('film-ep2/waktu.json')).items()));G=grade.make(1.04,.02)
dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',A],capture_output=True,text=True).stdout);N=int(dur*FPS)
def berkas(n):
    t=n/FPS
    for a,b,s in reversed(T):
        if t>=a-1e-6:return f'{D}/{s}_{n:04d}.jpg'
F=[berkas(n) for n in range(N)];X=[f for f in F if not os.path.exists(f)]
if X:raise SystemExit(f'kurang {len(X)} gambar: {X[:5]} ... {X[-1]}')
fn=lambda s:ImageFont.truetype('cap.ttf',int(s*Z));C=[];i=0
while i<len(K):
    a,b,t,s=K[i];j=i+1
    if t=='yo' and K[j][2]=='yo?':b,t=K[j][1],'yo-yo?';j+=1
    elif j<len(K) and K[j][2]!='yo' and K[j][3]==s and len(t)+len(K[j][2])<11 and not re.search(r'[.,!?]$',t) and K[j][0]-b<.12:b,t=K[j][1],t+' '+K[j][2];j+=1
    C.append([a,b,t.replace('Thirty four','Thirty-four').replace('yo yo?','yo-yo?')]);i=j
for x,y in zip(C,C[1:]):x[1]=min(y[0],x[1]+.25)
hh=int(170*Z)
def cap(t,k):
    q=Image.new('RGBA',(W,hh));d=ImageDraw.Draw(q);f=fn(84);w=d.textlength(t,f);z=84 if w<=W-70*Z else 84*(W-70*Z)/w;f=fn(z*k);w=d.textlength(t,f);d.text(((W-w)/2,hh/2),t,font=f,fill='#fff',anchor='lm',stroke_width=max(1,int(8*Z*k)),stroke_fill='#000');q=np.array(q);return q[:,:,[2,1,0]].astype('f4'),q[:,:,3:].astype('f4')/255
POP=[.82,1.07,1.0];P=[[cap(c[2],k) for k in POP] for c in C]
p=subprocess.Popen(['ffmpeg','-nostdin','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',A,'-c:v','libx264','-crf','20','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',O],stdin=subprocess.PIPE)
c=0;y=int(860*Z)
for n,b in enumerate(F):
    t=n/FPS;f=G(cv2.resize(cv2.imread(b),(W,H),interpolation=cv2.INTER_AREA))
    while c<len(C)-1 and t>=C[c+1][0]-.03:c+=1
    a,e,_=C[c]
    if a-.03<=t<e:
        k=min(2,int((t-a+.03)*FPS+.01));q,al=P[c][k];r=f[y:y+hh];f[y:y+hh]=(r*(1-al)+q*al).astype('u1')
    p.stdin.write(cv2.cvtColor(f,cv2.COLOR_BGR2RGB).tobytes())
p.stdin.close();p.wait();print('jadi',O,N,'gambar',round(dur,2),'detik')
