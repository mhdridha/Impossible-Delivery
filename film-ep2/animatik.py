# gambar kasar + suara = video utuh buat ditonton. python film-ep2/animatik.py out/papan suara.mp3 hasil.mp4 [lembar.jpg]
import cv2,json,sys,subprocess,re,numpy as np
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,'film');import grade
D,A,O=sys.argv[1:4];W,H=720,1280;FPS=30;K=json.load(open('film/../film/suara-ep2/kata.json'));G=grade.make(1.02,.05)
# adegan mulai di kata ke-berapa: [kata, kemunculan ke-n]
M=[('He',1),('then',1),('No',1),('One',1),('You',1),('and',2),('The',1),('Is',1),("It's",1),('The',2),('The',3),('He',2),('Then',1),('Thirty',1),('straight',1),('Upside',1),('speed',1),('The',4),('But',1),('His',1),("doesn't.",1),('Now',1),('And',1),('It',1),("Doesn't",1),('Wait,',1),('You',2),('For',1),("It's",2),('The',5),('The',6),('So',1),('So',2),('Then',2),("It's",3),('Send',1)]
def cari(w,n):
    c=0
    for a,b,t,s in K:
        if t==w:
            c+=1
            if c==n:return a
    raise SystemExit(f'gak ketemu {w} {n}')
T=[max(0,cari(*m)-.06) for m in M];T[0]=0
dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',A],capture_output=True,text=True).stdout);T.append(dur)
assert all(b>a for a,b in zip(T,T[1:])),[(M[i],T[i]) for i in range(len(M)) if T[i+1]<=T[i]]
if __name__=='__main__':
    im=[G(cv2.imread(f'{D}/{i:04d}.jpg')) for i in range(len(M))]
    # teks 1-2 kata
    F=ImageFont.truetype('cap.ttf',84);C=[];i=0
    while i<len(K):
        a,b,t,s=K[i];j=i+1
        if j<len(K) and K[j][3]==s and len(t)+len(K[j][2])<11 and not re.search(r'[.,!?]$',t) and K[j][0]-b<.12:b,t=K[j][1],t+' '+K[j][2];j+=1
        C.append([a,b,t.replace('Thirty four','Thirty-four').replace('yo yo?','yo-yo?')]);i=j
    for x,y in zip(C,C[1:]):x[1]=min(y[0],x[1]+.25)
    def cap(t):
        q=Image.new('RGBA',(W,170));d=ImageDraw.Draw(q);f=F;w=d.textlength(t,f)
        if w>W-70:f=ImageFont.truetype('cap.ttf',int(84*(W-70)/w));w=d.textlength(t,f)
        d.text(((W-w)/2,30),t,font=f,fill='#fff',stroke_width=8,stroke_fill='#000');return np.array(q)[:,:,[2,1,0,3]].astype('f4')
    P=[cap(c[2]) for c in C];p=subprocess.Popen(['ffmpeg','-nostdin','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',A,'-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',O],stdin=subprocess.PIPE)
    k=0
    for n in range(int(dur*FPS)):
        t=n/FPS
        while t>=T[k+1]-1e-6 and k<len(im)-1:k+=1
        u=(t-T[k])/(T[k+1]-T[k]);z=(1.0+.055*u if k%2 else 1.055-.055*u)*W/im[k].shape[1];h,w=im[k].shape[:2];M2=np.float32([[z,0,W/2-z*w/2],[0,z,H/2-z*h/2]]);f=cv2.warpAffine(im[k],M2,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        for c,q in zip(C,P):
            if c[0]-.03<=t<c[1]:
                y=860;r=f[y:y+170].astype('f4');al=q[:,:,3:]/255;f[y:y+170]=(r*(1-al)+q[:,:,:3]*al).astype('u1');break
        p.stdin.write(f.tobytes())
    p.stdin.close();p.wait()
    if len(sys.argv)>4:
        cw,ch,pad=300,533,14;cols=6;rows=-(-len(im)//cols);L=Image.new('RGB',(cols*(cw+pad)+pad,rows*(ch+96)+pad),'#f4efe4');d=ImageDraw.Draw(L);fn=ImageFont.truetype('cap.ttf',26);fs=ImageFont.truetype('cap.ttf',19)
        for i,m in enumerate(im):
            x=pad+i%cols*(cw+pad);y=pad+i//cols*(ch+96);L.paste(Image.fromarray(cv2.cvtColor(cv2.resize(m,(cw,ch),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB)),(x,y));d.text((x,y+ch+4),f'{i+1}   {T[i]:.1f}s',font=fn,fill='#b92c1a');t=' '.join(q[2] for q in K if T[i]-.001<=q[0]<T[i+1]-.001).replace('Thirty four','Thirty-four').replace('yo yo','yo-yo');ln='';yy=y+ch+34
            for w in t.split():
                if d.textlength(ln+' '+w,fs)>cw-4:d.text((x,yy),ln,font=fs,fill='#1b120e');yy+=22;ln=w
                else:ln=(ln+' '+w).strip()
            d.text((x,yy),ln,font=fs,fill='#1b120e')
        L.save(sys.argv[4],quality=90)
    print('adegan',len(im),'paling lama',max((round(b-a,2),i+1) for i,(a,b) in enumerate(zip(T,T[1:]))),'durasi',round(dur,2))
