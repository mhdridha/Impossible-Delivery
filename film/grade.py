import cv2,numpy as np
# colour back in: deeper darks, real whites, saturated mids; a touch warm in the light, cool in the shade
P=dict(x=[0,.12,.28,.50,.72,.86,1],y=[0,.050,.195,.520,.835,.955,1])
def lut(P,g=0):
    x=np.linspace(0,1,256);X,Y=np.array(P['x']),np.array(P['y']);d=np.diff(Y)/np.diff(X);m=np.r_[d[0],[0 if a*b<=0 else 2*a*b/(a+b) for a,b in zip(d,d[1:])],d[-1]];i=np.clip(np.searchsorted(X,x)-1,0,len(X)-2);h=(X[1:]-X[:-1])[i];u=(x-X[i])/h;y=(2*u**3-3*u**2+1)*Y[i]+(u**3-2*u**2+u)*h*m[i]+(-2*u**3+3*u**2)*Y[i+1]+(u**3-u**2)*h*m[i+1]
    y=y+g*(y*(1-y))*(2*y-.7);return np.clip(y*255,0,255)
def make(sat=1.12,warm=.05,P=P):
    L=np.stack([lut(P,-warm),lut(P,0),lut(P,warm)],-1).round().astype('u1')[None];w=np.array([.0722,.7152,.2126]);M=np.eye(3)*sat+(1-sat)*np.outer(np.ones(3),w);M=M.astype('f4')
    return lambda a:cv2.transform(cv2.LUT(a,L),M)
