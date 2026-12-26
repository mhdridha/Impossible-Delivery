# trembling = neighbouring frames differ more than frames three (or two) apart, somewhere in the picture
import cv2,numpy as np,glob,sys,re,collections
D=sys.argv[1];S=collections.defaultdict(list)
for f in glob.glob(D+'/*.jpg'):
    n,i=re.match(r'.*/(\w+)_(\d+)\.jpg',f).groups();S[n].append((int(i),f))
for n in sorted(S):
    L=sorted(S[n]);G=np.array([cv2.GaussianBlur(cv2.resize(cv2.imread(f,0),(135,240),interpolation=cv2.INTER_AREA),(3,3),0).astype('f4') for _,f in L]);o=[]
    for m in(2,3):
        a=np.abs(G[1:]-G[:-1]);b=np.abs(G[m:]-G[:-m]);k=min(len(b),len(a)-1);w=15;r=[]
        for s in range(0,max(1,k-w),w):
            A=a[s:s+w].mean(0);B=b[s:s+w].mean(0);r.append(((A>B*1.25)&(A>3)).mean()*100)
        o.append((max(r),(L[0][0]+w*int(np.argmax(r)))/30))
    print(n,len(L),'2-an: %.2f%% @%.1f   3-an: %.2f%% @%.1f'%(*o[0],*o[1]))
