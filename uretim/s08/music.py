# Short 08 müziği: 140 bpm, re minör/fa majör "asansör müziği" (bossa): vibrafon + naylon gitar + kontrbas + klave. Düşüşte susar, fren tutunca geri gelir. Döngülü (14 ölçü = 24 sn)
import sys,os;sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ses import *
D=24.0;m=Mix(D);B=D/56;E=B/2;b_=lambda n:n*B
TT=[b_(n) for n in(0,5,10,16,21,27,32,36,42,47,51.5)]
def env(t,d,a=.004,r=.05):return np.minimum(t/a,1)*np.clip((d-t)/r,0,1)
def vib(n,d=1.3):t=T(d);w=2*np.pi*f(n)*t;tr=1+.22*np.sin(2*np.pi*5.2*t);return (np.sin(w)*np.exp(-t*2.3)+.34*np.sin(3.98*w)*np.exp(-t*7)+.10*np.sin(9.9*w)*np.exp(-t*22))*tr*env(t,d,.002,.15)
def gtr(n,d=.7,br=.5): # naylon tel (Karplus-Strong)
    N=int(SR/f(n));x=lp(noise(N),2600+3000*br);y=np.zeros(int(d*SR));buf=x.copy();k=0;g=.994
    L=len(y);out=np.empty(L)
    for i in range(0,L,N):
        e=min(N,L-i);out[i:i+e]=buf[:e];buf=g*(.5*buf+.5*np.roll(buf,-1))
    return out*env(T(d)[:L],d,.002,.08)*.5
def kbas(n,d):t=T(d);w=2*np.pi*f(n)*t;return (np.sin(w+1.2*np.exp(-t*14)*np.sin(w))+.42*np.sin(2*w)*np.exp(-t*5)+.16*np.sin(3*w)*np.exp(-t*8)+.25*bp(noise(len(t)),700,2600)*np.exp(-t*90))*env(t,d,.004,.05)*np.exp(-t*1.7)
def rim():t=T(.08);return (np.sin(2*np.pi*1720*t)+.6*np.sin(2*np.pi*2630*t))*np.exp(-t*80)+.3*bp(noise(len(t)),1800,7000)*np.exp(-t*170)
def shk(d=.07):t=T(d);return hp(noise(len(t)),6500)*np.sin(np.pi*t/d)**2
def brush(d=.16):t=T(d);return bp(noise(len(t)),2200,9000)*np.exp(-t*26)*np.minimum(t/.008,1)
def trp(n,d):t=T(d);v=5.5*.004*np.sin(2*np.pi*5.5*t)*np.minimum(t/.3,1);p=np.cumsum(f(n)*(1+v))/SR;return lp(2*(p%1)-1,2600)*env(t,d,.025,.07)*.5
def strg(ns,d,g0=.3,g1=1,sp=13):t=T(d);o=sum(2*((f(n+q)*t+R.random())%1)-1 for n in ns for q in(-.07,.06));return lp(o,2400)*(.55+.45*np.sign(np.sin(2*np.pi*sp*t)))*np.interp(t/d,[0,1],[g0,g1])*env(t,d,.02,.05)/len(ns)/2
def iron(n=57,d=1.1):t=T(d);return sum(np.sin(2*np.pi*f(n)*k*t+i)*np.exp(-t*(3.4+2.6*i))*a for i,(k,a) in enumerate(((1,1),(1.58,.8),(2.24,.7),(2.92,.55),(4.16,.4),(5.43,.3))))*.42+.35*hp(noise(len(t)),2200)*np.exp(-t*85)
def kop(n=40,d=1.0): # çelik halat: çatlama + gergin tel sesi
    t=T(d);p=np.cumsum(f(n)*(1+1.5*np.exp(-t*16)))/SR;x=bp(noise(len(t)),900,9000)*np.exp(-t*46)*1.5;return x+.55*(np.sin(2*np.pi*p)+.6*np.sin(2*np.pi*2.7*p)+.5*np.sin(2*np.pi*5.1*p))*np.exp(-t*6.5)+.25*np.sin(2*np.pi*p*9.3)*np.exp(-t*13)
def ding(n=88,d=1.5):t=T(d);return sum(np.sin(2*np.pi*f(n)*k*t)*np.exp(-t*(3+2.5*i))/(1+i) for i,k in enumerate((1,2.0,3.01,4.2)))*.6*env(t,d,.002,.2)
def click(c=2300):t=T(.03);return (bp(noise(len(t)),1800,7000)+.7*np.sin(2*np.pi*c*t))*np.exp(-t*190)
def creak(d,a,b):t=T(d);k=t/d;w=np.cumsum(a+(b-a)*k+10*np.sin(2*np.pi*6*t))/SR;return bp(np.sign(np.sin(2*np.pi*w)),250,2400)*np.sin(np.pi*k)*.6
def duduk(d,a,b,v=7):t=T(d);k=t/d;p=np.cumsum(f(a+(b-a)*k**1.25)*(1+.018*np.sin(2*np.pi*v*t)))/SR;return (np.sin(2*np.pi*p)+.12*np.sin(4*np.pi*p)+.05*bp(noise(len(t)),1500,5000))*env(t,d,.03,.08)
def ruzgar(d,g0,g1,a=500,b=3200):t=T(d);return bp(noise(len(t)),a,b)*np.interp(t/d,[0,1],[g0,g1])*env(t,d,.05,.06)
def civ(d): # çelik sürtünmesi
    t=T(d);p=np.cumsum(2350-900*(t/d)**1.6+55*np.sin(2*np.pi*27*t)+35*np.sin(2*np.pi*71*t))/SR;x=np.sin(2*np.pi*p)+.55*np.sin(2*np.pi*1.503*p)+.3*np.sign(np.sin(2*np.pi*.5*p));return (.5*bp(x,900,7000)+.8*bp(noise(len(t)),2500,9000))*(.75+.25*np.sin(2*np.pi*33*t))*env(t,d,.01,.12)*np.interp(t/d,[0,.7,1],[1,.8,.3])
def alkis(d):
    x=np.zeros(int(d*SR));
    for i in range(int(d*85)):
        q=int(R.random()*(len(x)-3000));t=T(.05);x[q:q+len(t)]+=bp(noise(len(t)),900+R.random()*900,5200)*np.exp(-t*90)*(.4+R.random()*.6)
    return x*env(T(d)[:len(x)],d,.1,.5)
def heey(d=.9): # kalabalık "hey": gürültü değil, çok sesli ünlü
    t=T(d);o=0
    for i in range(14):
        n=50+R.random()*19;p=np.cumsum(f(n+2.2*np.minimum(t/.18,1)-1.5*(t/d))*(1+.01*np.sin(2*np.pi*(4+R.random()*3)*t)))/SR;s=2*((p+R.random())%1)-1;o=o+bp(s,480,820)+.7*bp(s,1600,2300)+.3*bp(s,2500,3300)
    return o*env(t,d,.07,.35)/9
# akorlar: her ölçü 4 vuruş
CH=[(38,[57,60,64,65]),(43,[57,59,64,65]),(43,[58,62,65,69]),(36,[58,61,64,69])]
AK=[CH[0],CH[1],CH[2],CH[3],CH[0],None,None,None,(41,[57,60,64,67]),None,None,(41,[57,60,64,67]),(43,[58,62,65,69]),(45,[55,58,61,64])]
def ac(q): # groove açık mı
    return (0<=q<18.2) or (33.9<=q<36) or (44<=q<56)
def gc(q):return 1 if q<16 else .8 if q<20 else 1
CLV={0,3,6,10,13}
for e in range(112):
    q=e/2
    if not ac(q):continue
    g=gc(q)
    if e%16 in CLV:m.add('drm',q*B,rim(),.30*g,.3)
    m.add('drm',q*B+(.008 if e%2 else 0),shk(),(.20 if e%2 else .11)*g,-.35)
    if e%8==4:m.add('drm',q*B,brush(),.34*g,.05)
    if e%8 in(0,):m.add('drm',q*B,kick(48),.55*g)
    if e%8 in(3,4):m.add('drm',q*B,kick(50),.34*g)
    k=AK[int(q//4)]
    if k:
        r,ns=k
        if e%8 in(0,3,4,7):m.add('bas',q*B,kbas(r+(0 if e%8 in(0,7) else 7 if r<43 else -5),E*(2.7 if e%8 in(0,4) else .95)),.55*g)
        if e%16 in(0,3,6,9,12,14):
            for j,n in enumerate(ns):m.add('gtr',q*B+j*.007,gtr(n,.55),.34*g,.28+.05*j)
# ezgi (vuruş, nota, uzunluk)
MEL=[(1,76,.5),(1.5,77,.5),(2,76,.5),(3,72,1),(4,74,.5),(4.5,76,.5),(5.5,71,1.5),(7,69,1),(8.5,74,.5),(9,77,.5),(9.5,81,1),(11,79,.5),(11.5,77,.5),(12.5,76,.5),(13,73,.5),(13.5,76,1),(15,79,.5),(15.5,81,.5),(16,77,1),(17.5,76,.7),
 (34,72,.5),(34.5,76,.5),(35,79,.5),(35.5,84,.5),
 (44,84,.5),(44.5,81,.5),(45,79,.5),(46,76,.5),(46.5,79,1),(48,81,.5),(48.5,77,.5),(49.5,74,1),(51,77,.5),(51.5,79,.5),(52.5,76,.5),(53,73,.5),(53.5,76,.5),(54.5,79,.5),(55,81,.5),(55.5,79,.5)]
for q,n,l in MEL:m.add('vib',q*B,vib(n,max(.9,l*B+.7)),.30,(-.25,.2)[int(q*2)%2]);m.add('vib',q*B,vib(n-12,.9),.10,0)
FX=lambda t,x,g,p=0,b='fx':m.add(b,t,x,g,p)
# kat geçişleri: kısa esinti + asansör zili
YON=[0,1,-1,0,-1,1,1,-1,0,1,0]
for i,t in enumerate(TT):
    if YON[i]:FX(t-.03,whoosh(.34,YON[i]<0),.40);FX(t+.27,lp(thud(),900),.45)
# 1: halat kopar
FX(.14,kop(38,1.1),1.25,-.05,'big');FX(.14,boom(.9,58),.6,0,'big');FX(.15,iron(50,.9),.35,.1,'big');FX(.24,whoosh(.4),.45,.4);GR=b_(2.5);FX(.20,heey(.55),.42);FX(GR,iron(46,1.0),.75,0,'big');FX(GR,thud(),1.0,0,'big');FX(GR+.02,creak(.8,70,140),.85);FX(GR+.06,heey(.6),.40);FX(.95,whoosh(.25),.35)
# 2: 6 kişi sayılır, ikinci sarsıntı
t=TT[1];FX(t+.02,iron(47,.8),.45,0,'big');FX(t+.02,thud(),.8)
for n in range(6):FX(t+.3+n*.11,pop(76+n*2),.34,(-.3,.3)[n%2])
FX(t+1.286,iron(45,.9),.5,0,'big');FX(t+1.286,thud(),.9);FX(t+1.32,creak(.5,90,60),.5);FX(t+1.36,duduk(.3,70,75,0),.14)
# 3: halatlar sayılır
t=TT[2]
for n in range(7):FX(t+.1+n*.13,(iron(57,.35) if n==3 else pop(74+[0,2,4,0,5,7,9][n])),.55 if n==3 else .40,-.5+n/6)
FX(t+1.45,ding(81),.36);FX(t+1.45,whoosh(.25),.3);FX(t+1.72,ding(88),.42)
# 4: hepsi kopar, düşüş
t=TT[3]
for n in range(6):FX(t+.13+n*.105,kop(36+[0,5,2,7,3,9][n],.7),.85,(-.5,.5,-.3,.3,-.1,.1)[n],'big')
dt=t+.13+5*.105+.02;FX(dt,boom(1.2,50),.9,0,'big');FX(dt+.05,duduk(1.5,91,66),.36,.1);FX(dt,ruzgar(1.48,.3,1),1.25);FX(dt+.3,heey(1.05),.95);FX(dt,strg([50,56,59,62],1.48,.4,1),.62)
# 5: çark hızlanır, KLAK
t=TT[4];TL=b_(3);x=0.0;u=0.0
while u<TL:
    FX(t+u,click(1500+1700*u/TL),.34+.2*u/TL,(-.3,.3)[int(x)%2]);FX(t+u,rim(),.10);x+=1;w=5+10*u/TL;u+=2.2/w*.5
FX(t,ruzgar(TL,.5,1,300,1800),.9);FX(t,strg([51,57,60,63],TL,.5,1,14),.80)
for q in range(6):FX(t+b_(q/2),kbas(39+q//2,E*.9),.55);FX(t+b_(q/2),kick(50),.45 if q%2==0 else .25)
FX(t,duduk(TL,62,81,9),.10);FX(t+TL,iron(52,1.3),1.05,0,'big');FX(t+TL,kop(45,.6),.55,0,'big');FX(t+TL,thud(),1.2,0,'big');FX(t+TL,boom(1.0,52),.6,0,'big');FX(t+TL+.22,creak(.95,90,200),.85);FX(t+TL+.1,strg([51,57,63,69],1.1,.9,.35,11),.55);FX(t+b_(4),kbas(38,B),.6);FX(t+b_(5),kbas(37,B),.6);FX(t+b_(4),kick(46),.5);FX(t+b_(5),kick(46),.55);FX(t+b_(5.5),kick(46),.4)
# 6: takozlar
t=TT[5];TS=b_(1.5);TB=b_(4);FX(t+.12,creak(.5,90,210),.45);FX(t,ruzgar(TS,.8,.6,300,2000),.5);FX(t+TS,iron(49,.9),.8,0,'big');FX(t+TS,civ(TB-TS+.08),.50,0);FX(t+TS,lp(noise(int((TB-TS)*SR)),260)*env(T(TB-TS)[:int((TB-TS)*SR)],TB-TS,.02,.15),1.2);FX(t,strg([52,58,61,64],TB,.6,1,14),.34);FX(t+TB,iron(44,1.0),.75,0,'big');FX(t+TB,thud(),1.0)
# 7: durur
t=TT[6];FX(t,civ(.5),.34);FX(t+.5,iron(41,1.1),.8,0,'big');FX(t+.5,thud(),1.2,0,'big');FX(t+.5,boom(.9,48),.6,0,'big')
for n in range(5):FX(t+.47+n*.03,lp(thud(),700),.4,-.4+.2*n)
FX(t+.60,ding(84),.5);FX(t+.72,ding(89),.45);FX(t+.95,heey(.7),.5)
# 8: 1854, trampet
t=TT[7];KES=b_(4);u=.15
while u<KES-.16:FX(t+u,bp(noise(int(.07*SR)),900,6500)*np.exp(-T(.07)[:int(.07*SR)]*42),.26+.62*(u/KES)**1.4,R.random()*.5-.25);u+=.0536
for q in(0,1,2,3):FX(t+b_(q),kick(46),.6);FX(t+b_(q),trp([48,48,52,55][q],B*.7),.46);FX(t+b_(q),trp([60,60,64,67][q],B*.7),.36)
FX(t+KES-.2,whoosh(.24),.75);FX(t+KES,thud(),1.1,0,'big');FX(t+KES,kop(43,1.0),1.05,0,'big');FX(t+KES,bp(noise(int(.2*SR)),300,1600)*np.exp(-T(.2)*26),.9,0,'big');FX(t+KES+.1,duduk(.55,84,77,0),.18);FX(t+KES+.22,strg([48,54,60,66],.62,.5,1,15),.62);FX(t+KES+.25,heey(.5),.35)
# 9: tırnaklar dişe girer, şapkalar havada
t=TT[8];FX(t+.05,creak(.16,160,260),.4);FX(t+b_(.5),iron(55,1.0),.95,-.2,'big');FX(t+b_(.5)+.02,iron(58,.9),.7,.3,'big');FX(t+b_(.5),thud(),1.2,0,'big');h=t+b_(2)
FX(t+b_(1),kbas(36,B),.55);FX(t+b_(1.5),kbas(40,E),.5);FX(t+b_(1),kick(48),.5)
for q in range(4):FX(t+b_(1+q/4),bp(noise(int(.07*SR)),900,6500)*np.exp(-T(.07)[:int(.07*SR)]*42),.22+.08*q)
for j,(q,n) in enumerate(((0,65),(.5,69),(1,72),(2,77))):
    for k in(0,4,7):FX(h+q*B,trp(n+k-(1 if k==4 and j in(1,) else 0),B*(.45 if j<2 else .9 if j<3 else 1.0)),.22,(-.3,0,.3)[k//4 if k<7 else 2])
FX(h,heey(1.1),.62);FX(h+.1,alkis(1.5),.34);FX(h,whoosh(.5),.4)
# 10-11: fren etiketi, kamera yükselir
t=TT[9];FX(t+.28,iron(64,.6),.35,-.4);FX(t+.48,iron(67,.6),.35,.4);FX(t+.30,ding(86),.22);t=TT[10];FX(t+.05,iron(62,.5),.35,.3);FX(t+.5,whoosh(1.2),.40);FX(t+1.25,creak(.65,60,150),.50)
for i in range(4):FX(t+1.35+i*.14,click(2600+300*i),.35,R.random()-.5)
for k,g in(('bas',.72),('gtr',1.5),('vib',1.5),('drm',.95),('big',.80),('fx',1.0)):m.b[k]*=g
for k in m.b:
    for ch in(0,1):x=m.b[k][:,ch];m.b[k][:,ch]=x-.45*lp(x,110)+.8*hp(x,1500)
m.out(sys.argv[1],send={'vib':.45,'gtr':.25,'fx':.16,'big':.5},rev=.38,tail=1.3,drive=1.9,loop=True)
