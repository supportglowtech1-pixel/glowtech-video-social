import numpy as np, wave, json, sys
sr=44100; D=20.5
def mk(v):
    ev=json.load(open(f'out/ev_{v}.json')); a=np.zeros(int(sr*D)); rng=np.random.default_rng(v)
    def add(sig,t):
        i=int(t*sr)
        if i>=len(a): return
        n=min(len(sig),len(a)-i); a[i:i+n]+=sig[:n]
    def whoosh(dur,amp):
        n=int(sr*dur); x=rng.standard_normal(n); env=np.sin(np.linspace(0,np.pi,n))**2
        # passa-basso a coefficiente variabile (vettorizzato a blocchi)
        out=np.zeros(n); y=0.0; al=0.02+0.25*env
        for k in range(0,n): y+=al[k]*(x[k]-y); out[k]=y
        return out/np.abs(out).max()*amp*env
    def tone(f,dur,amp,sweep=0,decay=30):
        t=np.arange(int(sr*dur))/sr; return amp*np.sin(2*np.pi*f*t*(1+sweep*t))*np.exp(-t*decay)
    def boom(amp=.5):
        t=np.arange(int(sr*.6))/sr; return amp*np.sin(2*np.pi*(60+80*np.exp(-t*12))*t)*np.exp(-t*6)
    W1=whoosh(.9,.38); W2=whoosh(.35,.14); W3=whoosh(.25,.09)
    for k,t in ev:
        if k=='boom': add(boom(),t)
        elif k=='err': add(tone(260,.2,.32,0,18),t)
        elif k=='tick': add(tone(1400,.08,.15),t)
        elif k=='whoosh': add(W1,t)
        elif k=='pop': add(tone(900,.14,.22,2),t)
        elif k=='ok': add(tone(1046,.25,.18,0,10)+np.pad(tone(1568,.2,.12,0,10),(int(.06*sr),0))[:int(.25*sr)],t)
        elif k=='swish': add(W2,t)
        elif k=='swish2': add(W3,t)
        elif k=='chime':
            tt=np.arange(int(sr*1.2))/sr; add(.2*sum(np.sin(2*np.pi*f*tt)*np.exp(-tt*3)/i for i,f in enumerate([880,1320,1760],1)),t)
    a=np.clip(a,-1,1); w=wave.open(f'out/sfx_{v}.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((a*32767).astype(np.int16).tobytes()); w.close()
for v in sys.argv[1:]: mk(int(v))
