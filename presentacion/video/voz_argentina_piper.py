import json,re,subprocess,sys,wave,numpy as np,onnxruntime as ort
M='vits-piper-es_AR-daniela-high/'
CFG=json.load(open(M+'es_AR-daniela-high.onnx.json')); IDS={k:v for k,v in CFG['phoneme_id_map'].items()}
SR=CFG['audio']['sample_rate']; INF=CFG['inference']
SESS=ort.InferenceSession(M+'es_AR-daniela-high.onnx',providers=['CPUExecutionProvider'])
REP=[('Amazon Ember','Amasón Émber'),('Amazon','Amasón'),('Hub','Jab'),('Locker','Loquer'),('QR','cu erre'),('part-time','part taim'),('“','"'),('”','"'),(' 24 ',' veinticuatro '),('17 pulgadas','diecisiete pulgadas'),('72 horas','setenta y dos horas')]
def prep(t):
    for a,b in REP: t=t.replace(a,b)
    return t
def phonemes(t):
    out=subprocess.run(['espeak-ng','-v','es-419','-q','--ipa=3' if False else '--ipa','--sep=','-x' if False else '--ipa',t],capture_output=True,text=True).stdout
    return re.sub(r'\s*\n\s*',' ',out).strip()
def ids_for(ph):
    seq=list(IDS['^']); 
    for ch in ph:
        if ch in IDS: seq+=IDS[ch]+IDS['_']
    seq+=list(IDS['$']); return seq
def say(t,length=1.0,noise=None,noisew=None):
    ph=phonemes(prep(t)); ids=ids_for(ph)
    x=np.array([ids],dtype=np.int64); l=np.array([len(ids)],dtype=np.int64)
    sc=np.array([noise or INF['noise_scale'],length,noisew or INF['noise_w']],dtype=np.float32)
    y=SESS.run(None,{'input':x,'input_lengths':l,'scales':sc})[0].squeeze().astype(np.float32)
    return y
def save(y,p):
    with wave.open(p,'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes())
if __name__=='__main__':
    t='Hola, les presento Amazon Hub Locker, una experiencia de retiro de pedidos pensada para que tus pedidos lleguen en tus tiempos.'
    print(phonemes(prep(t))); y=say(t); save(y,'muestra.wav'); print('dur %.1fs'%(len(y)/SR))
