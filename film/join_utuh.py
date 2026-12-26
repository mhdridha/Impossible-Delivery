# join_utuh.py <frames dir> <out.mp4>: dissolves where scenes overlap, straight cuts elsewhere, grade, captions, loudness
import cv2,numpy as np,subprocess,sys,json,re,os
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,'film');import grade;GR=grade.make(1.0,.05);A,OUT=sys.argv[1:3];kas='kasar' in OUT;FPS=30;W,H=1080,1920;F='font/LilitaOne.ttf'
P=json.load(open('film/peta.json'));SEG=[(q['n'],q['a'],q['b']) for q in P['seg']];D=P['dur'];n=int(D*FPS)
KW=json.load(open('film/kata3.json'));CP=[];i=0;small={'a','an','the','to','as','is','in','so','he','they','his','its','and','by','for','you','up','has','why','let','who','too','then','now','left','of','one','at','it','with','into','were',"he's",'she','her','gets','been','back'}
cl=lambda w:w.lower().strip('.,?!')
while i<len(KW):
    t,e,w=KW[i][:3];g=[w];j=i+1
    while len(g)<2 and j<len(KW) and not re.search(r'[.?!,]$',g[-1]) and len(' '.join(g+[KW[j][2]]))<=12 and KW[j][0]-t<.50 and (cl(g[-1]) in small or cl(KW[j][2]) in small):g.append(KW[j][2]);e=KW[j][1];j+=1
    CP.append((round(t-.03,2),' '.join(g)))
    if j>=len(KW) or KW[j][0]-e>.12:CP.append((min(e+.10,D),''))
    i=j
print(' | '.join(w for _,w in CP if w))
cache={}
def word(t,s):
    if (t,s) not in cache:
        f=ImageFont.truetype(F,int(104*s));im=Image.new('RGBA',(W,220));ImageDraw.Draw(im).text((W/2,110),t,font=f,fill='#fff',anchor='mm',stroke_width=int(11*s),stroke_fill='#0d0d10');a=np.asarray(im);cache[t,s]=(a[...,2::-1].astype('f4'),a[...,3:].astype('f4')/255)
    return cache[t,s]
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(min(1,max(0,(x-a)/(b-a))))
pj=lambda s,i:f'{A}/{s}_{i:04d}.jpg'
def plan(i):
    t=i/FPS;on=[q for q in SEG if q[1]-1e-6<=t<=q[2]+1e-6 and os.path.exists(pj(q[0],i))]
    if len(on)>1 and on[0][2]-on[1][1]<.03:on=on[1:]          # a straight cut: the new scene wins
    return t,on
miss=[i for i in range(n) if not plan(i)[1]];print('kurang',miss)
if '--cek' in sys.argv:sys.exit()
def ld(s,i):
    a=cv2.imread(pj(s,i));return a if a.shape[0]==H else cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC)
ff=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',__import__('os').environ.get('SUARA','film/mix-utuh.wav'),'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-af','loudnorm=I=-14:TP=-2:LRA=11','-c:v','libx264','-preset','veryfast' if kas else 'medium','-crf','26' if kas else '18','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:a','aac','-b:a','192k','-ar','48000','-t',str(n/FPS),'-movflags','+faststart',OUT],stdin=subprocess.PIPE)
last=None
for i in range(n):
    t,on=plan(i)
    if not on:x=last.copy()
    else:
        x=ld(on[0][0],i)
        if len(on)>1:k=ss(on[1][1],on[0][2],t);x=cv2.addWeighted(x,1-k,ld(on[1][0],i),k,0)
        last=x.copy()
    x=GR(x);c=[q for q in CP if q[0]<=t+1e-6]
    if c and c[-1][1]:
        s=[.88,.96,1.0][min(2,int((t-c[-1][0])*FPS+.01))];col,al=word(c[-1][1],s);y0=1190;r=x[y0:y0+220];x[y0:y0+220]=(r*(1-al)+col*al).astype('u1')
    ff.stdin.write(x.tobytes())
ff.stdin.close();print(ff.wait(),n)
