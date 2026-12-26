import cv2,numpy as np,glob,sys
sys.path.insert(0,'film');import grade
from PIL import Image,ImageDraw,ImageFont
a=grade.make(1.12,.05)(cv2.imread(glob.glob('out/th1/*.jpg')[0]));F='font/LilitaOne.ttf'
g=np.linspace(0,1,1920)[:,None,None];s=np.clip((g-.68)/.25,0,1);a=(a*(1-.45*s)).astype('u1')
im=Image.fromarray(a[...,::-1]).convert('RGBA')
def tx(t,x,y,sz,fill,rot,st):
    L=Image.new('RGBA',(1400,600));d=ImageDraw.Draw(L);f=ImageFont.truetype(F,sz);d.text((700,310+st//2),t,font=f,fill='#0d0d10',anchor='mm',stroke_width=st+6,stroke_fill='#0d0d10');d.text((700,300),t,font=f,fill=fill,anchor='mm',stroke_width=st,stroke_fill='#0d0d10');L=L.rotate(rot,resample=Image.BICUBIC);im.alpha_composite(L,(max(0,x-700),y-300),(max(0,700-x),0))
tx('WHY THE',330,1548,120,'#ffffff',4,16);tx('HOLES?!',480,1705,235,'#ffd23a',4,24)
im.convert('RGB').save('episode-1/thumbnail.jpg',quality=93)
