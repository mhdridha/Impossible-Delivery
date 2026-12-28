# Ukuran warna dan cahaya persis cara kit Ricks (reference/kit-reports/grade.md). python3 alat/ukur_warna.py nama=video|folder ...
import cv2,sys,glob,os,numpy as np
T=dict(siang=[.134,.205,.417,.571,.706,.895,.967,.429,82.8,33.8,54.9],dalam=[.084,.121,.257,.448,.607,.870,.942,.422,68,28.4,54.9])
K=['p1','p5','p25','tengah','p75','p95','p99','jenuh','warna-warni','C50','C90']
def satu(f):
    f=cv2.resize(f,(270,480),interpolation=cv2.INTER_AREA);f=np.delete(f,np.r_[318:396],0)
    x=f[:,:,::-1].astype('f4')/255;Y=x@np.float32([.2126,.7152,.0722]);h=cv2.cvtColor(f,cv2.COLOR_BGR2HSV).astype('f4');v=h[:,:,2]>38
    r,g,b=[x[:,:,i]*255 for i in range(3)];rg=r-g;yb=.5*(r+g)-b;cf=np.hypot(rg.std(),yb.std())+.3*np.hypot(rg.mean(),yb.mean())
    L=cv2.cvtColor(f.astype('f4')/255,cv2.COLOR_BGR2LAB);C=np.hypot(L[:,:,1],L[:,:,2]);m=(L[:,:,0]>40)&(L[:,:,0]<85);C=C[m] if m.sum()>50 else np.zeros(1)
    return [*np.percentile(Y,[1,5,25,50,75,95,99]),np.median(h[:,:,1][v])/255,cf,*np.percentile(C,[50,90])]
def frames(a,n=48):
    if os.path.isdir(a):return [cv2.imread(f) for f in sorted(glob.glob(a+'/*.jpg'))]
    c=cv2.VideoCapture(a);N=int(c.get(7));O=[]
    for i in np.linspace(3,N-6,n).astype(int):
        c.set(1,int(i));ok,f=c.read()
        if ok:O.append(f)
    return O
def baris(n,F):
    m=np.median([satu(f) for f in F],0);print(f'{n:14}'+' '.join(f'{x:8.1f}' if x>1.5 else f'{x:8.3f}' for x in m));return m
def kepala():
    print(' '*14+' '.join(f'{k[:8]:>8}' for k in K))
    for n,t in T.items():print(f'Ricks {n:8}'+' '.join(f'{x:8.1f}' if x>1.5 else f'{x:8.3f}' for x in t))
if __name__=='__main__':
    kepala()
    for a in sys.argv[1:]:
        n,v=a.split('=');baris(n,frames(v))
