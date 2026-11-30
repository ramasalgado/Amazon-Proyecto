import numpy as np, wave
SR=44100; DUR=220.0; N=int(SR*DUR); t=np.arange(N)/SR
BPM=78; beat=60/BPM; bar=4*beat
f=lambda m:440*2**((m-69)/12)
# Am - F - C - G (cada acorde = 2 compases)
ch=[(57,[57,60,64,67]),(53,[53,57,60,64]),(48,[48,52,55,60]),(55,[55,59,62,65])]
seg=2*bar
L=np.zeros(N); R=np.zeros(N)
def add(buf,start,sig,g=1.0):
    s=int(start*SR); e=min(N,s+len(sig))
    if s<N: buf[s:e]+=sig[:e-s]*g
nseg=int(DUR/seg)+2
for k in range(nseg):
    root,notes=ch[k%4]; st=k*seg; ln=seg+2.0
    tt=np.arange(int(ln*SR))/SR
    env=np.minimum(1,tt/1.6)*np.minimum(1,np.maximum(0,(ln-tt)/2.0))
    pad=np.zeros_like(tt)
    for m in notes:
        for dt in (-0.12,0.0,0.12):
            fr=f(m+12)*2**(dt/12)
            pad+=np.sin(2*np.pi*fr*tt)+0.25*np.sin(2*np.pi*2*fr*tt)+0.08*np.sin(2*np.pi*3*fr*tt)
    pad*=env*0.012
    add(L,st,pad*0.95); add(R,st,pad*1.05)
    bass=np.sin(2*np.pi*f(root-12)*tt)*env*0.10
    add(L,st,bass); add(R,st,bass)
# arpegio suave (corcheas)
pat=[0,2,1,3,2,1,3,2]
step=beat/2; i=0; tm=bar  # arranca después de un compás
while tm<DUR:
    k=int(tm/seg); notes=ch[k%4][1]
    m=notes[pat[i%8]]+12
    tt=np.arange(int(1.4*SR))/SR
    fr=f(m)
    sig=(np.sin(2*np.pi*fr*tt)+0.35*np.sin(2*np.pi*2*fr*tt)+0.12*np.sin(2*np.pi*3*fr*tt))*np.exp(-tt*3.2)*np.minimum(1,tt/0.008)*0.05
    pan=0.5+0.35*np.sin(i*0.9)
    add(L,tm,sig,1-pan); add(R,tm,sig,pan)
    tm+=step; i+=1
st=np.stack([L,R],1); st/=np.max(np.abs(st))/0.8
pcm=(st*32767).astype('<i2')
with wave.open('base.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('ok')
