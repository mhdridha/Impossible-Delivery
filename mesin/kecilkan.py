# mesin/kecilkan.py DIR TAR : kecilin gambar ke 540x960 lalu bungkus, biar cepat diunduh
import cv2,glob,os,sys,subprocess
from multiprocessing import Pool
D,T=sys.argv[1:3];O=D.rstrip('/')+'-kecil'
def f(p):cv2.imwrite(O+'/'+os.path.basename(p),cv2.resize(cv2.imread(p),(540,960),interpolation=cv2.INTER_AREA),[1,90])
if __name__=='__main__':
    os.makedirs(O,exist_ok=True)
    with Pool(5) as q:q.map(f,glob.glob(D+'/*.jpg'))
    subprocess.run(['tar','cf',T,'-C',os.path.dirname(O) or '.',os.path.basename(O)],check=True);print(len(os.listdir(O)),'gambar',os.path.getsize(T)//1024//1024,'MB')
