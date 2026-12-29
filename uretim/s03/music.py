# Short 03 müziği: 90 bpm, do minör, salınımlı sokak ritmi (elektrikli piyano + kontrbas + döküm demir sesleri), döngülü (12 ölçü = 32 sn)
import sys,os;sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ses import *
D=32.0;m=Mix(D);B=D/48;S=B/4;b_=lambda n:n*B
def env(t,d,a=.004,r=.05):return np.minimum(t/a,1)*np.clip((d-t)/r,0,1)
def ep(n,d=1.6):t=T(d);w=2*np.pi*f(n)*t;return (np.sin(w+1.1*np.exp(-t*5)*np.sin(w))+.16*np.sin(14*w)*np.exp(-t*30))*np.exp(-t*2.1)*(1+.18*np.sin(2*np.pi*5.2*t))*env(t,d,.003,.12)
def ub(n,d):t=T(d);w=2*np.pi*f(n)*t+.5*np.exp(-t*30);return np.tanh(1.5*(np.sin(w)+.42*np.sin(2*w)*np.exp(-t*4)+.2*np.sin(3*w)*np.exp(-t*7)))*np.exp(-t*2.0)*env(t,d,.005,.05)+.15*lp(noise(int(d*SR)),900)*np.exp(-T(d)*60)
def snr():t=T(.3);return (bp(noise(len(t)),900,6500)*np.exp(-t*17)*.75+np.sin(2*np.pi*(185*t+30*(1-np.exp(-t*50))/50))*np.exp(-t*24)*.8)
def rim():t=T(.08);return (np.sin(2*np.pi*1750*t)+.6*np.sin(2*np.pi*2610*t))*np.exp(-t*70)
def hh(d=.05,c=6800):t=T(d);return hp(noise(len(t)),c)*np.exp(-t*75)
def horn_(ms,d=.4):t=T(d);o=sum(2*((f(n)*(1+.012*np.exp(-t*25))*t)%1)-1 for n in ms);return lp(o,2600)*env(t,d,.02,.12)/len(ms)
def iron(n=57,d=1.1,br=1):t=T(d);return sum(np.sin(2*np.pi*f(n)*k*t+i)*np.exp(-t*(3.2+2.6*i))*a for i,(k,a) in enumerate(((1,1),(1.58,.8),(2.24,.7),(2.92,.55),(4.16,.4),(5.43,.3*br),(7.1,.2*br))))*.42+.35*hp(noise(len(t)),2200)*np.exp(-t*85)
def scr(d,a=1800,b=5200,rate=38):t=T(d);return bp(noise(len(t)),a,b)*(.45+.55*np.abs(np.sin(2*np.pi*rate*t+3*np.sin(9*t))))*np.sin(np.pi*np.minimum(t/d,1))**.6
def drag(d):t=T(d);return bp(noise(len(t)),160,1300)*(.5+.5*np.abs(np.sin(2*np.pi*17*t)))*np.sin(np.pi*t/d)**.7
def fall(d,a=900,b=180):t=T(d);return np.sin(2*np.pi*np.cumsum(a*(b/a)**(t/d))/SR)*env(t,d,.03,.03)
def tone(a,b,d):t=T(d);return np.sin(2*np.pi*np.cumsum(a+(b-a)*t/d)/SR)*env(t,d,.03,.06)
def click():t=T(.03);return (bp(noise(len(t)),1800,7000)+.7*np.sin(2*np.pi*2300*t))*np.exp(-t*190)
def creak(d,a,b):t=T(d);k=t/d;w=np.cumsum(a+(b-a)*k+10*np.sin(2*np.pi*6*t))/SR;return bp(np.sign(np.sin(2*np.pi*w)),250,2200)*np.sin(np.pi*k)*.6
def ding(n=84):t=T(1.0);return sum(np.sin(2*np.pi*f(n)*k*t)*np.exp(-t*(4+3*i))/(1+i) for i,k in enumerate((1,2.0,3.01)))*.6
CH=[(36,[58,62,63,67]),(41,[56,60,63,67]),(32,[55,60,63,67]),(31,[59,62,65,68])]
#      başla bitir davul bas piyano
SEC=[(0,4,1,1,1),(4,8,1,1,.8),(8,12,.75,.8,.5),(12,18,.8,1,.8),(18,22,.12,.35,.35),(22,27,1,1,1),(27,30,.3,.5,1),(30,34,1,1,1),(34,38,.7,.9,.35),(38,45,1.05,1,1),(45,48,.45,.7,.8)]
def lv(q):
    for a,b,d,s,l in SEC:
        if a<=q<b-1e-9:return d,s,l
    return 1,1,1
KK=[(0,1),(3,.55),(7,.75),(10,.9)];LINE=[(0,0,2.6),(3,12,1),(6,7,1.7),(8,0,1.4),(10,-2,1),(11,0,1.6),(14,7,1.4)]
for bar in range(12):
    root,ns=CH[bar%4];t0=lambda i:b_(bar*4)+i*S+(S*.24 if i%2 else 0)
    for i,g in KK:
        d=lv(bar*4+i/4)[0];m.add('drm',t0(i),kick(47),.78*g*d)
    if bar%2:m.add('drm',t0(13),kick(47),.45*lv(bar*4+3)[0])
    for i in(4,12):d=lv(bar*4+i/4)[0];m.add('drm',t0(i),snr(),.5*d);m.add('dmr',t0(i),iron(62,.35),.12*d)
    for i in range(16):
        d=lv(bar*4+i/4)[0];m.add('drm',t0(i),hh(.09 if i%8==6 else .045),(.17 if i%4==2 else .10 if i%2==0 else .065)*d,.3)
        if i in(5,9,15):m.add('drm',t0(i),rim(),.10*d,-.4)
    for i,o,l in LINE:
        s=lv(bar*4+i/4)[1];n=root+o;m.add('bas',t0(i),ub(n if n>=31 else n+12,S*l),.46*s)
    for i,l in((0,1),(6,.65),(11,.8)):
        a=lv(bar*4+i/4)[2]
        for j,n in enumerate(ns):m.add('ep',t0(i)+j*.006,ep(n+(12 if (i==11 and j==3) else 0),1.5 if i!=6 else .5),.15*a*l,(-.35,.1,.35,-.1)[j])
    if bar in(1,5,8,10):
        for i in(14,):m.add('hrn',t0(i),horn_([n+12 for n in ns[1:]],.3),.12)
t=np.arange(int(D*SR))/SR;cr=np.zeros(len(t))
for k in R.integers(0,len(t)-60,260):cr[k:k+40]+=R.standard_normal(40)*np.exp(-np.arange(40)/9)*R.random()
m.add('drm',0,hp(cr,1500),.035)
FX=lambda t,x,g,p=0,b='fx':m.add(b,t,x,g,p)
T1,T2,T2b,T3,T4,T5,T6,T6b,T7,T8,T8b,T9,T10,T11,T12=[b_(n) for n in(4,8,10,12,15,18,22,24.5,27,30,32,34,38,41,45)]
# 1: düşen kapak
FX(0,creak(.7,150,210),.26,.2);FX(.74,fall(.68,1100,190),.16);FX(.74,whoosh(.7),.45);FX(1.42,boom(1.9,42),1.05,0,'big');FX(1.42,iron(45,1.8),.55,0,'big');FX(1.60,iron(47,1.0),.22,.2,'big');FX(1.76,iron(50,.8),.12,-.2,'big')
# 2: üç kez sıkışma
for h,n,p in((.5,57,-.3),(1.28,59,.3),(2.06,55,0)):FX(T1+h,iron(n,1.1),.62,p);FX(T1+h,thud(),.7);FX(T1+h-.2,whoosh(.22),.25)
FX(T1-.05,whoosh(.4),.35)
# 3: soru, kırıcı
FX(T2-.15,drag(.6),.7);FX(T2-.15,whoosh(.5),.4);FX(T2+.27,pop(72),.4);FX(T2+.36,pop(79),.3)
for i in range(13):FX(T2b+.12+i*.046,thud(),.36*(1 if i%2 else .75),(-.2,.2)[i%2]);FX(T2b+.12+i*.046,bp(noise(int(.035*SR)),700,3800),.13)
FX(T2b+.78,iron(52,.7),.25)
# 4-5: tebeşir
for h,d in((.08,.42),(.9,.35)):FX(T3+h,scr(d),.24,-.2)
FX(T3+.52,pop(76),.4);FX(T3+1.22,pop(79),.35);FX(T4+.08,scr(.47,1500,4600),.3,.2);FX(T4+.5,pop(84),.42);FX(T4+.52,ding(79),.22);FX(T4+.98,tone(240,620,.3),.12);FX(T4+1.08,tone(240,480,.3),.10)
# 6: kuyunun dibi
FX(T5-.04,whoosh(.4,False),.4);FX(T5+.35,drag(.6),.85,0,'big');FX(T5+.95,tone(300,520,.45),.10,0,'big')
for h,n in((.12,91),(.55,88),(1.15,93)):FX(T5+h,pop(n),.16,.4,'big')
FX(T5+1.58,fall(.7,820,140),.2,0,'big');FX(T5+1.7,whoosh(.62),.7);FX(T5+2.3,boom(1.4,44),1.0);FX(T5+2.3,iron(46,1.3),.6)
# 7: kumpas
w=lambda a:abs(np.cos(a))+abs(np.sin(a))
last=0
for i in range(150):
    u=i/150*1.6;k=min(max((u-.08)/1.54,0),1);k=4*k**3 if k<.5 else 1-(-2*k+2)**3/2
    v=int(w(k*2.356)*66/2.2)
    if v!=last:FX(T6+u,click(),.20,(-.3,.3)[v%2]);last=v
FX(T6-.15,drag(.55),.6);FX(T6b,whoosh(.3),.35);FX(T6b+.7,ding(84),.34);FX(T6b+.78,ding(91),.22)
for i in range(5):FX(T6b+.1+i*.3,click(),.10)
# 8: pergel
for i in range(3):FX(T7+.3+i*.26,tone(300+i*90,460+i*110,.28),.13,(-.4,0,.4)[i]);FX(T7+.3+i*.26,scr(.27,2200,6000),.12)
FX(T7+1.14,iron(64,1.2),.4);FX(T7+1.16,ding(86),.22)
# 9
FX(T8,whoosh(.3),.3)
for i in range(5):FX(T8+.1+i*.25,click(),.12)
FX(T8b+.05,whoosh(.3),.35);FX(T8b+.34,iron(61,1.2),.62);FX(T8b+.34,thud(),.8);FX(T8b+.64,ding(84),.32);FX(T8b+.7,ding(88),.22)
# 10: ağırlık
FX(T9-.15,drag(.5),.6);FX(T9+.4,creak(.75,80,130),.42);FX(T9+.45,tone(180,520,.65),.13);FX(T9+1.12,thud(),.7);FX(T9+1.12,iron(48,.8),.25);FX(T9+1.4,creak(.9,95,120),.36)
# 11: yuvarlanma
t=T(2.0);FX(T10,lp(noise(len(t)),420)*(.55+.45*np.sin(2*np.pi*4.4*t))*env(t,2.0,.15,.2),.85);FX(T10,bp(noise(len(t)),900,2600)*(.5+.5*np.sin(2*np.pi*8.8*t))*env(t,2.0,.15,.2),.07)
for i in range(6):FX(T10+.18+i*.37,thud(),.26,(-.3,-.1)[i%2])
# 12: oturtma
FX(T11-.04,whoosh(.35),.35);FX(T11+.50,thud(),.8,-.4);FX(T11+.50,iron(50,.5),.3,-.4);FX(T11+.62,buzz(.25),.3,-.4)
for h,n in((.44,57),(1.45,60),(2.25,64)):FX(T11+h,iron(n,.9),.5,.4);FX(T11+h,thud(),.6,.4)
FX(T11+1.5,creak(.5,140,200),.26,-.4)
# 13: dönüş
FX(T12-.12,drag(.45),.55);FX(T12+.5,tone(420,840,.5),.12);FX(T12+.55,ding(79),.18);FX(T12+1.0,pop(81),.3);FX(T12+1.05,creak(.93,95,150),.32,.2);FX(T12+1.3,whoosh(.68),.3)
# telefon hoparlörü için denge: bas az, orta ve tiz çok
for k,g in(('bas',.66),('ep',1.7),('hrn',1.5),('dmr',1.3)):m.b[k]*=g
for k in m.b:
    for ch in(0,1):x=m.b[k][:,ch];m.b[k][:,ch]=x-.38*lp(x,95)+1.0*hp(x,1300)
m.out(sys.argv[1],send={'ep':.3,'fx':.18,'dmr':.5,'hrn':.4,'big':.9},rev=.42,tail=1.5,drive=1.62,loop=True)
