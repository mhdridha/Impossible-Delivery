import cv2,numpy as np,glob,sys
sys.path.insert(0,'film');import grade
d,o,c,w=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);G=grade.make(1.02,.05);f=sorted(glob.glob(d+'/*.jpg'));im=[cv2.resize(G(cv2.imread(x)),(w,w*16//9),interpolation=cv2.INTER_AREA) for x in f]
while len(im)%c:im.append(im[0]*0)
cv2.imwrite(o,np.vstack([np.hstack(im[i:i+c]) for i in range(0,len(im),c)]))
