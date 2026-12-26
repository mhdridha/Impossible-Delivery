# forced alignment, free and local: word times inside a recording
import pocketsphinx as ps,numpy as np,subprocess,sys,json
def pcm(f,sr=16000,af='loudnorm=I=-18:TP=-2,acompressor=threshold=-30dB:ratio=4:attack=3:release=80:makeup=6'):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',af,'-f','s16le','-ac','1','-ar',str(sr),'-'],capture_output=True).stdout,'i2')
def align(f,text):
    x=pcm(f).tobytes();d=ps.Decoder(lm=None,samprate=16000,beam=1e-80,wbeam=1e-60,pbeam=1e-80);d.set_align_text(text);d.start_utt();d.process_raw(x,full_utt=True);d.end_utt()
    return [(s.word,s.start_frame/100,s.end_frame/100) for s in d.seg()]
if __name__=='__main__':
    T=open(sys.argv[2]).read().lower();import re
    w=re.sub(r"[^a-z' ]+",' ',T);r=align(sys.argv[1],' '.join(w.split()));json.dump(r,open(sys.argv[3],'w'));print(' '.join(f'{a:.2f}:{w}' if w not in('<sil>','<s>','</s>') else f'[{b-a:.2f}]' for w,a,b in r))
