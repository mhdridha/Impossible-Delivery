# Ukur terang-gelap video: python3 alat/ukur_cahaya.py nama=video.mp4 ...   (bagian tulisan gak ikut dihitung)
import cv2,sys,numpy as np
def baca(v,n=60):
    c=cv2.VideoCapture(v);N=int(c.get(7));O=[]
    for i in np.linspace(3,N-6,n).astype(int):
        c.set(1,int(i));ok,f=c.read()
        if ok:O.append(cv2.resize(f[:int(f.shape[0]*.64)],(216,246),interpolation=cv2.INTER_AREA))
    return O
def ukur(F):
    R=[]
    for f in F:
        L=cv2.cvtColor(f,cv2.COLOR_BGR2LAB).astype('f4');l=L[:,:,0]/2.55;h=cv2.cvtColor(f,cv2.COLOR_BGR2HSV).astype('f4');p=np.percentile(l,[2,10,25,50,75,90,98]);d=l<30
        R.append([*p,100*np.mean(l<20),100*np.mean(l>92),l.std(),h[:,:,1].mean()/2.55,L[:,:,2].mean()-128,(L[:,:,2][d].mean()-128) if d.sum()>50 else np.nan,p[5]-p[1]])
    return np.nanmean(np.array(R),0)
K=['p2','p10','p25','tengah','p75','p90','p98','%gelap<20','%putih>92','sebar','warna','kuning','kuning-bayangan','p90-p10']
if __name__=='__main__':
    print(' '*12+' '.join(f'{k[:9]:>9}' for k in K))
    for a in sys.argv[1:]:
        n,v=a.split('=');print(f'{n:12}'+' '.join(f'{x:9.1f}' for x in ukur(baca(v))))
