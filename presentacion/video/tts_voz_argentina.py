import json,subprocess,re,wave,sys
import numpy as np
SUB=json.load(open('guion.json'))
VOICE=sys.argv[1] if len(sys.argv)>1 else 'es-419'
SPEED=sys.argv[2] if len(sys.argv)>2 else '150'
PITCH=sys.argv[3] if len(sys.argv)>3 else '42'
REP=[('Amazon Ember','Amasón Émber'),('Amazon','Amasón'),('Hub','Jab'),('Locker','Loquer'),('QR','cu erre'),('part-time','part taim'),('Tomás','Tomás'),('“','"'),('”','"'),('24','veinticuatro'),('17','diecisiete'),('72','setenta y dos')]
import functools
@functools.lru_cache(None)
def phon(w):
    return subprocess.run(['espeak-ng','-v',VOICE,'-q','-x',w],capture_output=True,text=True).stdout.strip()
def rio(w):
    # yeísmo rioplatense: ll / y consonántica -> "sh"
    if re.search(r'll|y(?=[aeiouáéíóú])',w.lower()) and len(w)>1:
        p=phon(w).replace('J^','S').replace('jj','S')
        return '[['+p+']]'
    return w
def prep(t):
    for a,b in REP: t=t.replace(a,b)
    return re.sub(r"[A-Za-zÁÉÍÓÚáéíóúñÑüÜ]+",lambda m:rio(m.group(0)),t)
def synth(text,out):
    subprocess.run(['espeak-ng','-v',VOICE,'-s',SPEED,'-p',PITCH,'-w',out,text],check=True,stderr=subprocess.DEVNULL)
def read(p):
    with wave.open(p) as w: sr=w.getframerate(); d=np.frombuffer(w.readframes(w.getnframes()),dtype='<i2').astype(np.float32)/32768
    return sr,d
for i,t in enumerate(SUB,1):
    sents=re.split(r'(?<=[.!?:])\s+',t); parts=[]; sr=None
    for k,s in enumerate(sents):
        synth(prep(s),'tmp.wav'); sr,d=read('tmp.wav'); parts.append(d)
        pause=0.38 if s.endswith(('.','?','!')) else 0.22
        if k<len(sents)-1: parts.append(np.zeros(int(sr*pause),dtype=np.float32))
    y=np.concatenate(parts); 
    with wave.open('v%02d.wav'%i,'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes())
    print('%02d %.1fs'%(i,len(y)/sr))
