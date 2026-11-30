import numpy as np, wave
rng=np.random.default_rng(7)
SR=44100; DUR=220.0; N=int(SR*DUR)
BPM=108; beat=60/BPM; bar=4*beat; s16=beat/4
f=lambda m:440*2**((m-69)/12)
# C - G - Am - F  (cada acorde = 1 compás)
prog=[(48,[60,64,67,72]),(43,[59,62,67,71]),(45,[57,60,64,69]),(41,[57,60,65,69])]
L=np.zeros(N); R=np.zeros(N)
def add(t,sig,gl=1.0,gr=1.0):
    s=int(t*SR); e=min(N,s+len(sig))
    if s<N and e>s: L[s:e]+=sig[:e-s]*gl; R[s:e]+=sig[:e-s]*gr
def tt(d): return np.arange(int(d*SR))/SR
def kick():
    x=tt(0.32); fr=48+110*np.exp(-x*28); ph=2*np.pi*np.cumsum(fr)/SR
    return np.sin(ph)*np.exp(-x*9)*0.9
def snare():
    x=tt(0.22); n=rng.standard_normal(len(x)); b=np.sin(2*np.pi*190*x)*np.exp(-x*22)
    return (n*np.exp(-x*19)*0.35+b*0.35)
def hat(o=False):
    x=tt(0.25 if o else 0.07); n=rng.standard_normal(len(x)); n=np.diff(n,prepend=0)
    return n*np.exp(-x*(18 if o else 70))*0.16
def pluck(m,d=0.55,g=0.05):
    x=tt(d); fr=f(m)
    return (np.sin(2*np.pi*fr*x)+0.4*np.sin(2*np.pi*2*fr*x)+0.15*np.sin(2*np.pi*3*fr*x))*np.exp(-x*6.5)*np.minimum(1,x/0.004)*g
def stab(notes,d=0.28,g=0.022):
    x=tt(d); s=np.zeros_like(x)
    for m in notes:
        for dt in (-0.1,0.1):
            fr=f(m)*2**(dt/12); s+=np.sign(np.sin(2*np.pi*fr*x))*0.0+np.sin(2*np.pi*fr*x)+0.3*np.sin(2*np.pi*2*fr*x)
    return s*np.exp(-x*8)*np.minimum(1,x/0.004)*g
def bassn(m,d):
    x=tt(d); fr=f(m)
    return (np.sin(2*np.pi*fr*x)+0.35*np.sin(2*np.pi*2*fr*x))*np.exp(-x*3.0)*np.minimum(1,x/0.006)*0.22
nb=int(DUR/bar)+1
for b in range(nb):
    t0=b*bar; root,notes=prog[b%4]
    drums = b>=4          # 4 compases de intro sin batería
    # bajo: patrón corchea sincopado
    for k,(pos,dur) in enumerate([(0,1.5),(1.5,0.5),(2.5,1.0),(3.5,0.5)]):
        m=root+(12 if k==3 else 0)
        add(t0+pos*beat,bassn(m,dur*beat*0.95),1,1)
    # acordes: stab al contratiempo
    if b>=2:
        for pos in (0.5,1.5,2.5,3.5):
            if b%2==0 or pos!=3.5:
                add(t0+pos*beat,stab(notes),0.9,1.1)
    # arpegio 16avos
    pat=[0,1,2,3,2,1,2,3,0,2,3,1,3,2,1,2]
    for i in range(16):
        if b>=1:
            m=notes[pat[i]]+12*(1 if i%4==3 else 0)
            p=0.5+0.3*np.sin((b*16+i)*0.7)
            add(t0+i*s16,pluck(m),1-p,p)
    if drums:
        for q in range(4):
            add(t0+q*beat,kick(),1,1)                    # bombo a negras
            add(t0+(q+0.5)*beat,hat(False),0.8,1.2)       # hi-hat contratiempo
        for q in (1,3): add(t0+q*beat,snare(),1,1)        # caja en 2 y 4
        add(t0+3.75*beat,hat(True),1.2,0.8)
        for i in (1,5,9,13): add(t0+i*s16,hat(False),1.1,0.9)
# pad suave para dar cuerpo
for b in range(nb):
    t0=b*bar; notes=prog[b%4][1]; ln=bar+0.3; x=tt(ln)
    env=np.minimum(1,x/0.15)*np.minimum(1,np.maximum(0,(ln-x)/0.3))
    pad=np.zeros_like(x)
    for m in notes: pad+=np.sin(2*np.pi*f(m)*x)+0.2*np.sin(2*np.pi*2*f(m)*x)
    add(t0,pad*env*0.010,0.9,1.1)
st=np.stack([L,R],1); st/=np.max(np.abs(st))/0.85
with wave.open('base2.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype('<i2').tobytes())
print('ok')
