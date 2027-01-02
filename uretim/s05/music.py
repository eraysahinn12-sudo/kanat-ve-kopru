# Short 05 müziği: 104,3 bpm, mi bemol majör, kalipso/soka: çelik davul (steel pan) + 3-3-2 sentez bas + fren kampanası. Ezme sahnesinde sanayi vuruşları, dipte boğuk. Döngülü (9 ölçü = 20,7 sn)
import sys,os;sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ses import *
D=20.7;m=Mix(D);B=D/36;S=B/4;b_=lambda n:n*B
def env(t,d,a=.004,r=.05):return np.minimum(t/a,1)*np.clip((d-t)/r,0,1)
def pan(n,d=1.1,g=1): # çelik davul: güçlü oktav, kısa tokmak sesi
    t=T(d);w=2*np.pi*f(n)*t*(1+.004*np.exp(-t*40));return (np.sin(w)*np.exp(-t*3.6)+.85*np.sin(2*w+.4)*np.exp(-t*5.2)*np.minimum(t/.006,1)+.42*np.sin(3.007*w)*np.exp(-t*9)+.22*np.sin(4.03*w)*np.exp(-t*15)+.12*np.sin(6.1*w)*np.exp(-t*28)+.25*bp(noise(len(t)),900,4200)*np.exp(-t*160))*env(t,d,.0015,.12)*.62
def bas(n,d):t=T(d);w=2*np.pi*f(n)*t;return np.tanh(1.8*(np.sin(w)+.55*np.sin(2*w)+.3*np.sin(3*w)+.18*np.sin(4*w)))*env(t,d,.005,.04)*np.exp(-t*1.4)*.75
def kampana(hi=1):t=T(.2);return (np.sin(2*np.pi*2150*t)+.7*np.sin(2*np.pi*3270*t)+.5*np.sin(2*np.pi*5130*t))*np.exp(-t*(26 if hi else 52))*.5+.2*hp(noise(len(t)),6000)*np.exp(-t*120)
def conga(a=190,b=150):t=T(.24);return np.sin(2*np.pi*np.cumsum(b+(a-b)*np.exp(-t*40))/SR)*np.exp(-t*17)+.25*bp(noise(len(t)),900,3000)*np.exp(-t*130)
def trampet():t=T(.16);return .6*bp(noise(len(t)),1300,7500)*np.exp(-t*30)+.5*np.sin(2*np.pi*215*t)*np.exp(-t*34)
def shk(d=.06):t=T(d);return hp(noise(len(t)),7000)*np.sin(np.pi*t/d)**2
def iron(n=57,d=1.1):t=T(d);return sum(np.sin(2*np.pi*f(n)*k*t+i)*np.exp(-t*(3.4+2.6*i))*a for i,(k,a) in enumerate(((1,1),(1.58,.8),(2.24,.7),(2.92,.55),(4.16,.4),(5.43,.3))))*.42+.35*hp(noise(len(t)),2200)*np.exp(-t*85)
def ding(n=88,d=1.4):t=T(d);return sum(np.sin(2*np.pi*f(n)*k*t)*np.exp(-t*(3.4+2.5*i))/(1+i) for i,k in enumerate((1,2.0,3.01,4.2)))*.6*env(t,d,.002,.2)
def kay(a,b,d,v=0,h=.25):t=T(d);k=t/d;p=np.cumsum(f(a+(b-a)*k)*(1+v*np.sin(2*np.pi*9*t)))/SR;return (np.sin(2*np.pi*p)+h*np.sin(4*np.pi*p)+h*.5*np.sin(6*np.pi*p))*env(t,d,.01,.05)
def blup(n=70,d=.11):t=T(d);p=np.cumsum(f(n)*(1+1.6*(t/d)**1.6))/SR;return np.sin(2*np.pi*p)*np.sin(np.pi*np.minimum(t/d*1.15,1))**1.2
def sicra(d=.9,a=1):t=T(d);n=noise(len(t));return (1.1*bp(n,500,2600)*np.exp(-t*9)+.9*hp(n,3200)*np.minimum(t/.05,1)*np.exp(-t*5.5)+.6*lp(n,420)*np.exp(-t*16))*a
def buru(d): # metal buruşması
    x=np.zeros(int(d*SR));
    for i in range(int(d*70)):
        q=int(R.random()**1.5*(len(x)-4000));t=T(.07);k=900+R.random()*3800;x[q:q+len(t)]+=(bp(noise(len(t)),k,min(k*2.2,15000))+.5*np.sin(2*np.pi*k*t))*np.exp(-t*70)*(.3+R.random())
    return x
def creak(d,a,b):t=T(d);k=t/d;w=np.cumsum(a+(b-a)*k+10*np.sin(2*np.pi*6*t))/SR;return bp(np.sign(np.sin(2*np.pi*w)),250,2600)*np.sin(np.pi*k)*.6
def tok(n=55):t=T(.22);return (np.sin(2*np.pi*f(n)*t)+.8*np.sin(2*np.pi*f(n)*2.31*t)+.5*np.sin(2*np.pi*f(n)*4.1*t))*np.exp(-t*38)+.7*bp(noise(len(t)),500,2800)*np.exp(-t*75)
def strg(ns,d,g0=.3,g1=1,sp=13):t=T(d);o=sum(2*((f(n+q)*t+R.random())%1)-1 for n in ns for q in(-.07,.06));return lp(o,2600)*(.55+.45*np.sign(np.sin(2*np.pi*sp*t)))*np.interp(t/d,[0,1],[g0,g1])*env(t,d,.02,.05)/len(ns)/2
def sis(d): # şişme: hava + yükselen gıcırtı
    t=T(d);return .7*bp(noise(len(t)),900,5200)*(t/d)**.6*env(t,d,.01,.02)+.5*kay(62,86,d,.03,.5)
def motor(d,a,b):t=T(d);p=np.cumsum(f(a+(b-a)*t/d))/SR;return lp(np.sign(np.sin(2*np.pi*p))+.6*(2*(p*1.5%1)-1),1500)*env(t,d,.03,.03)*.4
def dudut(d):t=T(d);return lp(sum(2*((f(n)*t*(1+.002*np.sin(2*np.pi*5*t)))%1)-1 for n in(51,58,63,67)),2600)*env(t,d,.04,.14)/3
# akorlar (vuruş aralığı, bas kökü, pan akoru)
AK=[(0,4,39,[67,70,75]),(4,6.5,44,[68,72,75]),(14.5,18.5,44,[68,72,75]),(18.5,21,46,[68,70,74]),(21,23,46,[65,68,74]),(23,25,39,[67,70,75]),(25,27,36,[67,72,75]),(27,29.5,41,[68,72,75]),(29.5,32.25,46,[68,70,74]),(32.25,34,39,[67,70,75]),(34,36,46,[68,70,74])]
def ak(q):
    for a,b,r,n in AK:
        if a<=q<b:return r,n
    return None
def acik(q):return 0<=q<6.5 or 15.75<=q<36
BP=(0,3,6,8,11,14)
for i in range(36*4):
    q=i/4;k=ak(q);e=i%16
    if not acik(q):continue
    g=.55 if 27<=q<29.5 else 1
    if i%4==0:m.add('drm',q*B,kick(50),.66*g)
    if e in(3,6,11,14):m.add('drm',q*B,trampet(),(.46 if e in(6,14) else .30)*g,.1)
    m.add('drm',q*B+(.006 if i%2 else 0),shk(),(.17 if i%4==2 else .08),-.3)
    if e in(0,2,3,6,8,10,11,14):m.add('drm',q*B,kampana(e in(0,6,10)),.17*g,.45)
    if e in(5,7,13,15):m.add('drm',q*B,conga(*( (230,185) if e in(5,13) else (170,135))),.34*g,-.45)
    if k:
        r,ns=k
        if e in BP:m.add('bas',q*B,bas(r+(0 if e in(0,8,6) else 7 if r<42 else -5 if e in(3,11) else 0),S*(2.6 if e in(0,3,8,11) else 1.7)),.52)
        if e in(2,6,10,14):
            for j,n in enumerate(ns):m.add('pdc',q*B+j*.006,pan(n,.5),.20,-.3+.3*j)
# çelik davul ezgisi (vuruş, nota)
MEL=[(0,82),(.75,79),(1,82),(1.5,84),(2.25,82),(2.5,79),(3,75),(3.5,77),(4,80),(4.5,84),(4.75,82),(5.25,80),(5.5,84),(6,87),
 (16.75,80),(17,84),(17.5,87),(18,84),(18.5,82),(19,80),(19.25,82),(20,86),(20.5,82),(21,80),(22,82),(22.25,84),(22.5,86),
 (23,87),(23.5,82),(23.75,79),(24.75,82),(25.5,84),(25.75,87),(26,91),(26.5,87),
 (27,84),(27.5,80),(28,77),(28.5,80),(29,84),(29.5,82),(30.5,86),(31.5,89),(32.25,87),(32.75,82),(33,84),(33.5,87),(34,86),(34.5,82),(34.75,80),(35,82),(35.5,86)]
for q,n in MEL:
    m.add('mel',q*B,pan(n,1.2),.50,(-.2,.2)[int(q*4)%2]);m.add('mel',q*B+.012,pan(n-12 if n>84 else n-5 if 0 else n-12,.8),.14,0)
# tremolo bitişleri (pan tremolosu)
for a,l,ns in((3.5,.5,(77,)),(26.5,.5,(87,)),(31.75,.5,(89,))):
    for j in range(int(l*B/.055)):m.add('mel',a*B+j*.055,pan(ns[0],.3),.20,.2*(-1)**j)
FX=lambda t,x,g,p=0,b='fx':m.add(b,t,x,g,p)
def kabarcik(t0,t1,n,g=.3,lo=66,hi=92):
    for i in range(n):FX(t0+(t1-t0)*R.random(),blup(lo+R.random()*(hi-lo),.05+R.random()*.09),g*(.4+R.random()*.6),R.random()*1.4-.7)
# 1: çivi suya, balığın kafasına; balık şişer; düdük
FX(.12,sicra(.9),1.05,.05);FX(.14,blup(58,.16),.7);FX(.14,conga(300,120),.7);kabarcik(.2,1.0,12)
FX(.50,ding(93,1.0),.85,-.1);FX(.50,iron(76,.5),.5,-.1);FX(.52,kay(84,72,.16),.22)
P=b_(1.75);FX(P-.22,sis(.26),.75);FX(P,pop(60),1.0);FX(P,conga(420,170),.9);FX(P+.02,kay(70,82,.18,.02),.30);FX(P+.05,creak(.35,190,320),.30)
FX(b_(3),dudut(.62),1.0,-.1);kabarcik(1.2,2.2,8,.2)
# 2: kamera uzaklaşır
t=b_(4);FX(t-.08,whoosh(.5),.55);FX(t+.1,whoosh(.9,False),.4);FX(t+.85,ding(87),.34);FX(t+.85,pop(82),.4)
# 3: pres
t=b_(6.5);H=[b_(7.5),b_(8.5),b_(9.5)]
FX(t,motor(H[0]-t,33,45),.55);FX(t,strg([51,54,57,60],b_(3),.35,1,13),.60);FX(t+.05,sicra(.5,.4),.5)
for i in range(12):
    q=6.5+i/4
    if i%4 in(0,3) :FX(b_(q),kick(46),.5)
    if i%2==0:FX(b_(q),kampana(0),.26,.4)
for i,h in enumerate(H):
    FX(h-.16,whoosh(.18),.5);FX(h,iron((45,42,38)[i],1.2),1.15,(-.15,.15,0)[i],'big');FX(h,thud(),1.3,0,'big');FX(h,boom(1.0,52),.75,0,'big');FX(h+.01,buru((.42,.42,.34)[i]),1.0);FX(h+.03,creak(.34,(120,150,180)[i],(70,90,110)[i]),.7)
FX(H[0]+.25,motor(b_(1)-.28,38,48),.45);FX(H[1]+.25,motor(b_(1)-.28,41,52),.45);FX(H[2]+.44,ding(82),.5);FX(H[2]+.44,pan(75,.9),.5);FX(H[2]+.58,pan(70,.9),.45);FX(b_(10.5),pan(63,1.0),.45)
# 4: küp düşer, batar
t=b_(11.35);SU=t+.42;DB=b_(13.75);FX(t-.03,motor(.24,50,40),.35);FX(t,kay(88,58,.42,.01),.34);FX(SU-.02,sicra(1.5,1.25),1.35);FX(SU,boom(1.2,50),.95,0,'big');FX(SU,thud(),1.2,0,'big');FX(SU+.1,lp(noise(int((DB-SU)*SR)),520)*env(T(DB-SU)[:int((DB-SU)*SR)],DB-SU,.1,.2),1.5)
kabarcik(SU+.05,DB+.3,40,.42,58,88);FX(SU+.1,kay(63,39,DB-SU-.12,.012,.35),.30)
for i in range(4):FX(b_(12.25+i*.5),lp(kick(44),300),.6);FX(b_(12.25+i*.5),lp(pan((63,58,55,51)[i],.9),900),.9)
FX(DB,iron(38,1.2),.75,0,'big');FX(DB,thud(),1.4,0,'big');FX(DB,boom(.9,46),.9,0,'big')
# 5: vinç, PAT, suya iniş
t=b_(14.5);FX(t-.06,whoosh(.4),.5);AC=b_(15.75);FX(t,motor(AC-t,40,58),.50);FX(t+.1,sicra(.6,.5),.6);FX(t,strg([56,60,63,68],AC-t,.3,1,12),.45)
for i in range(4):FX(t+i*(AC-t)/4,pan((63,68,72,75)[i],.5),.42)
FX(AC-.2,creak(.2,160,420),.6);FX(AC,pop(56),1.1);FX(AC,conga(500,160),1.0);FX(AC,iron(63,1.0),.75,0,'big');FX(AC+.02,sis(.2),.4)
for j,n in enumerate((68,72,75,80)):FX(AC+j*.03,pan(n,1.2),.42,-.3+.2*j)
DU=b_(14.5+2.1)+.36;FX(DU-.34,kay(84,68,.32,.01),.20);FX(DU,sicra(1.2,1.1),1.1);FX(DU,boom(.8,62),.6,0,'big');kabarcik(DU+.1,DU+.8,10,.25)
for j in range(4):FX(DU+.08+j*.05,pan((75,80,84,87)[j],.9),.34)
# 6: iki ağırlık, balıklar iter
t=b_(18.5)
for i in range(3):FX(t+.04+i*.07,blup(66+5*i,.14),.5,-.4+.4*i)
for i,h in enumerate((b_(19.75),b_(21.25))):FX(h-.3,kay(92-4*i,70-4*i,.29,.01),.24);FX(h,iron(43-i*3,.9),.9,(-.25,.25)[i],'big');FX(h,thud(),1.2,0,'big');FX(h,boom(.8,54),.6,0,'big');FX(h+.03,sicra(.7,.5),.6);FX(h+.12,kay(63+3*i,75+3*i,.3,.05,.5),.24);kabarcik(h+.05,h+.6,8,.28)
# 7: terazi
t=b_(23);FX(t-.14,whoosh(.4),.6);FX(t,sicra(.5,.35),.5);FX(t+.1,creak(.4,110,80),.35);I=t+b_(1.15);FX(I-.36,kay(90,74,.34),.18);FX(I,sicra(.9,.9),.95);FX(I,conga(260,90),.9);FX(I+.06,creak(.5,90,150),.45)
E=t+b_(2.35)
for j,n in enumerate((75,79,82,87)):FX(E+j*.045,pan(n,1.3),.44,-.3+.2*j)
FX(E,ding(94),.35)
# 8: beton gemi
t=b_(27);FX(t-.14,whoosh(.4,False),.6);FX(t,sicra(.5,.35),.5);FX(t+.10,tok(57),.7,-.2);FX(t+.28,tok(52),.7,.2);FX(t+.44,sicra(.5,.6),.7,-.3);FX(t+.44,kay(64,88,.3,0,.3),.34,-.2);FX(t+1.06,sicra(.7,.8),.8,.3);FX(t+1.06,blup(58,.16),.6,.3);FX(t+.55,lp(dudut(.5),1100),.34,-.3)
# 9: TOK TOK TOK
t=b_(29.5)
for i,q in enumerate((.4,.9,1.4)):FX(t+b_(q),tok(58-i),1.45,.15,'big');FX(t+b_(q),iron(81,.25),.30,.15)
FX(t+b_(1.6),sis(.16),.6);FX(t+b_(1.8),pop(62),.9);FX(t+b_(1.8),kay(72,86,.22,.03,.4),.36)
# 10: HOP, çivi havada; döngü
t=b_(32.25);FX(t-.14,whoosh(.4),.6);FX(t,sicra(.5,.35),.5);h=t+b_(.95);FX(h-.12,kay(60,66,.1),.25);FX(h,kay(64,91,.34,.0,.3),.42);FX(h+.27,sicra(.5,.5),.6);FX(h,conga(360,150),.7)
for i in range(7):FX(h+.38+i*.13,whoosh(.12),.22,(-.3,.3)[i%2])
FX(D-.5,kay(93,80,.49,.01),.20)
for k,g in(('bas',.66),('pdc',1.0),('mel',1.05),('drm',.90),('big',.72),('fx',.92)):m.b[k]*=g
for k in m.b:
    for ch in(0,1):x=m.b[k][:,ch];m.b[k][:,ch]=x-.45*lp(x,110)+.55*hp(x,1500)
m.out(sys.argv[1],send={'mel':.35,'pdc':.3,'fx':.16,'big':.4},rev=.34,tail=1.1,drive=2.0,loop=True)
