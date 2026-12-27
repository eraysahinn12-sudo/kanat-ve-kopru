import numpy as np
from scipy.signal import fftconvolve,butter,sosfilt
from scipy.io import wavfile
SR=44100;D=177.0;N=int(SR*D);R=np.random.default_rng(4)
bus={k:np.zeros((N+SR*4,2),np.float32) for k in('pad','plk','bass','drm','fx')}
def add(b,t,x,g=1,pan=0):
    i=int(t*SR)
    if i<0 or i>=N:return
    x=np.asarray(x,np.float32);e=min(len(x),len(bus[b])-i);l=np.cos((pan+1)*np.pi/4)*1.414;r=np.sin((pan+1)*np.pi/4)*1.414
    bus[b][i:i+e,0]+=x[:e]*g*l;bus[b][i:i+e,1]+=x[:e]*g*r
def T(d):return np.arange(int(d*SR))/SR
def f(m):return 440*2**((m-69)/12)
def lp(x,c,o=2):return sosfilt(butter(o,min(c,SR*.45),'low',fs=SR,output='sos'),x)
def hp(x,c,o=2):return sosfilt(butter(o,c,'high',fs=SR,output='sos'),x)
def bp(x,a,b):return sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def pad(ms,d,cut=1400):
    t=T(d+1.2);o=0
    for m in ms:
        for det in(-.06,.05):
            p=f(m+det)*t+R.random();o=o+(2*(p%1)-1)
    env=np.minimum(t/.7,1)*np.clip((d+1.2-t)/1.2,0,1);return lp(o,cut)*env/len(ms)/2
def pluck(m,d=.9,br=3.0):
    t=T(d);w=2*np.pi*f(m)*t;return np.sin(w+br*np.exp(-t*9)*np.sin(2*w))*np.exp(-t*5.2)*np.minimum(t/.004,1)
def bass(m,d):
    t=T(d);w=2*np.pi*f(m)*t;return np.tanh(1.6*(np.sin(w)+.35*np.sin(2*w)))*np.minimum(t/.01,1)*np.clip((d-t)/.06,0,1)*np.exp(-t*.9)
def kick():
    t=T(.38);return np.sin(2*np.pi*(48*t+ 95*(1-np.exp(-t*34))/34))*np.exp(-t*9)
def hat(d=.06):
    t=T(d);return hp(R.standard_normal(len(t)),7500)*np.exp(-t*60)
def snap():
    t=T(.22);return bp(R.standard_normal(len(t)),1100,4200)*np.exp(-t*24)
beat=.625;bar=beat*4
# chords: Am F C G , bridge Dm Bb F C ; dark Am Dm
CH={'Am':(45,[57,60,64,69]),'F':(41,[57,60,65,69]),'C':(48,[55,60,64,67]),'G':(43,[55,59,62,67]),'Dm':(38,[57,62,65,69]),'E':(40,[56,59,64,68]),'Em':(40,[55,59,64,67])}
prog=['Am','F','C','G','Am','F','Dm','E']
def sect(t):
    # pad,pluck,bass,drums levels
    if t<13.7:return(.8,.45,0,0,1100)
    if t<69.7:return(.7,.8,.8,.75,1500)
    if t<83.1:return(.75,.75,.8,.6,1500)
    if t<87.2:return(.8,.0,.0,0,700)
    if t<96.2:return(.75,.8,.8,.75,1500)
    if t<109.3:return(.85,.75,.35,0,1700)
    if t<117.1:return(.8,.5,.5,0,1000)
    if t<121.6:return(.8,.7,.7,.45,1400)
    if t<126.6:return(.9,.0,.0,0,650)
    if t<137:return(.65,.35,.75,.35,900)
    if t<148.9:return(.8,.15,.3,0,750)
    if t<153.6:return(.8,.8,.6,.4,1700)
    if t<172:return(.8,.9,.85,.8,2000)
    return(.8,.5,.3,0,1500)
nb=int(D/bar)+1
for b in range(nb):
    t0=b*bar;s=sect(t0+.05);name=prog[b%8]
    if 121<t0<149:name=['Am','Dm','Am','E'][b%4]
    if t0>=149:name=['F','G','C','Am','F','G','C','C'][int((t0-149)/bar)%8]
    root,ns=CH[name];add('pad',t0,pad(ns,bar,s[4]),.5*s[0]);add('pad',t0,pad([root],bar,500),.22*s[0])
    arp=[0,2,1,3,2,1,3,2]
    for i in range(8):
        t=t0+i*beat/2;q=sect(t)
        if q[1]:add('plk',t,pluck(ns[arp[i]]+12,.9,2.2 if t<13 else 3),.2*q[1]*(1 if i%2==0 else .7),(-.5 if i%2 else .5)*.7)
        if q[3]:add('drm',t,hat(),.10*q[3]*(1 if i%2 else .55),.25)
    for i in range(4):
        t=t0+i*beat;q=sect(t)
        if q[2] and i in(0,2):add('bass',t,bass(root if i==0 else root+(0 if b%2 else 7 if name not in('E',) else 0),beat*1.7),.42*q[2])
        if q[3]:
            if i in(0,2):add('drm',t,kick(),.62*q[3])
            else:add('drm',t,snap(),.24*q[3])
# --- fx
def whoosh(d=.8,up=True):
    t=T(d);n=R.standard_normal(len(t));k=t/d;a=lp(n,900);b=bp(n,900,5000);e=np.sin(np.pi*k)**2;return (a*(1-k)+b*k if up else a*k+b*(1-k))*e
def boom(d=1.6,fr=46):
    t=T(d);return np.sin(2*np.pi*(fr*t+60*(1-np.exp(-t*22))/22))*np.exp(-t*3.2)+.25*lp(R.standard_normal(len(t)),500)*np.exp(-t*9)
def pop(m=84):
    t=T(.13);return np.sin(2*np.pi*f(m)*(t+.25*t*t*8))*np.exp(-t*34)
def thud():
    t=T(.35);return np.sin(2*np.pi*(70*t+70*(1-np.exp(-t*40))/40))*np.exp(-t*13)+.3*lp(R.standard_normal(len(t)),1200)*np.exp(-t*40)
def crack(n=9,d=.5):
    x=np.zeros(int((d+.1)*SR))
    for _ in range(n):
        i=int(R.random()*d*SR);t=T(.03);c=hp(R.standard_normal(len(t)),2500)*np.exp(-t*190);x[i:i+len(c)]+=c*(.4+R.random()*.6)
    return x
def shatter():
    t=T(1.5);x=hp(R.standard_normal(len(t)),3000)*np.exp(-t*9)*.7
    for _ in range(40):
        s=R.random()**1.8*1.0;fr=2200+R.random()*5200;i=int(s*SR);u=T(.35);x[i:i+len(u)]+=(np.sin(2*np.pi*fr*u)*np.exp(-u*22)*.16*(1.2-s))[:len(x)-i]
    return x
for t in(17.75,35.0,47.8,69.6,96.1,109.2,117.0,126.5,139.6,153.5,157.8,162.7):add('fx',t-.35,whoosh(.9),.20)
add('fx',1.0,whoosh(2.6),.12);add('fx',12.7,whoosh(1.3),.30);add('fx',13.95,boom(),.75)
for t,m in((.65,79),(4.35,83),(10.5,88),(18.7,79),(26.5,83),(31.3,86),(43.85,86),(52.1,79),(56.7,83),(61.1,86),(66.3,81),(79.3,79),(87.2,86),(106.4,84),(110.1,79),(118.1,79),(163.1,79),(163.6,84)):add('fx',t,pop(m),.17)
for d in(40,40.8,41.6,42.4):add('fx',d+.33,thud(),.62)
add('fx',83.5,crack(16,1.5),.34);add("fx",85.2,shatter(),.42);add('fx',85.2,boom(1.4),.6);add('fx',85.2,whoosh(1.4,False),.4)
t=T(24.5-2);hiss=bp(R.standard_normal(len(t)),2500,7000);e=np.interp(t+70.4,[70.4,71.4,77,78.2],[0,1,1,0]);add('fx',70.4,hiss*e,.028)
t=T(10);hiss=bp(R.standard_normal(len(t)),2500,7000)*np.interp(t,[0,.6,8.8,9.9],[0,1,1,0]);add('fx',86.2,hiss,.03)
t=T(5);add('fx',100.3,bp(R.standard_normal(len(t)),4000,9000)*np.interp(t,[0,.6,3.4,4.6],[0,1,1,0]),.022)
for i in range(14):add('fx',104.8+i*.2+R.random()*.08,pop(96+int(R.random()*10)),.05,R.random()-.5)
add('fx',121.75,boom(3.4,38),.7)
# tank pump: hit at each pressure peak
tt=np.arange(130.9,137,.001);ff_=np.clip((tt-130.9)/6.1,0,1);ph=(tt-130.9)*.55+ff_**2*6.5
for k in range(1,12):
    ix=np.searchsorted(ph,k-.5)
    if ix<len(tt):add('fx',tt[ix]-.12,whoosh(.3),.16);add('fx',tt[ix],thud(),.26+.03*k)
add('fx',134.6,whoosh(2.5),.3);add('fx',137.0,boom(2.6),.95);add('fx',137.0,crack(26,.6),.5);add('fx',140.8,crack(22,2.6),.32);add('fx',149.0,whoosh(1.4),.22)
# --- mix
ir=np.stack([R.standard_normal(int(2.4*SR))*np.exp(-T(2.4)*2.6) for _ in(0,1)],1);ir=np.stack([lp(ir[:,c],5200) for c in(0,1)],1);ir/=np.sqrt((ir**2).sum(0))
wet=bus['plk']*.55+bus['pad']*.25+bus['fx']*.22+bus['drm']*.06
rev=np.stack([fftconvolve(wet[:,c],ir[:,c])[:len(wet)] for c in(0,1)],1)
k=bus['pad']*.62+bus['plk']+bus['bass']*.85+bus['drm']+bus['fx']+rev*.55
k=k[:N];k=np.stack([hp(k[:,c],32) for c in(0,1)],1);k=k/np.abs(k).max()*1.7;k=np.tanh(k)*.9
tt=np.arange(N)/SR;k*=(np.interp(tt,[0,.4,D-4.5,D-.2],[0,1,1,0]))[:,None]
wavfile.write('music.wav',SR,(k*32767).astype(np.int16))
for a in range(0,177,12):print(a,round(20*np.log10(np.sqrt((k[a*SR:(a+12)*SR]**2).mean())+1e-9),1),end=' | ')
