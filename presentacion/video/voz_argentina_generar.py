import json,re,sys,numpy as np
from piper import *
L=float(sys.argv[1]); pause=float(sys.argv[2]) if len(sys.argv)>2 else 0.34
SUB=json.load(open('../tts/guion.json'))
SUB[0]=SUB[0].replace('Hola, soy Santiago y les presento','Hola, les presento')
tot=0; D=[]
for i,t in enumerate(SUB,1):
    sents=re.split(r'(?<=[.!?:])\s+',t); parts=[]
    for k,s in enumerate(sents):
        parts.append(say(s,length=L))
        if k<len(sents)-1: parts.append(np.zeros(int(SR*pause),dtype=np.float32))
    y=np.concatenate(parts); save(y,'n%02d.wav'%i); D.append(len(y)/SR); tot+=D[-1]
print('L=%.2f total %.1f s'%(L,tot),' '.join('%.1f'%d for d in D))
json.dump(D,open('AUD.json','w'))
