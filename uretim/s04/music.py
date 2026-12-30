# Short 04 müziği: 96 bpm, sol miksolidyen, 3-3-2 ritim (kalimba + kauçuk bas + tahta blok "tak tak"), döngülü (12 ölçü = 30 sn)
import sys,os;sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ses import *
D=30.0;m=Mix(D);B=D/48;S=B/4;b_=lambda n:n*B
def env(t,d,a=.004,r=.05):return np.minimum(t/a,1)*np.clip((d-t)/r,0,1)
def kal(n,d=1.1):t=T(d);w=2*np.pi*f(n)*t;return (np.sin(w)*np.exp(-t*4.2)+.32*np.sin(2.0*w+.4)*np.exp(-t*9)+.22*np.sin(5.42*w)*np.exp(-t*34)+.05*np.sign(np.sin(w*1.003))*np.exp(-t*16))*env(t,d,.0015,.1)
def pan(n,d=2.2):t=T(d);w=2*np.pi*f(n)*t;return sum(a*np.sin(k*w)*np.exp(-t*q) for k,a,q in((1,1,1.8),(2.003,.55,2.6),(2.997,.3,3.8),(4.02,.1,7)))*env(t,d,.004,.3)
def rub(a,b,d):t=T(d);fr=f(a)+(f(b)-f(a))*np.minimum(t/.06,1);w=2*np.pi*np.cumsum(fr)/SR;return np.tanh(1.9*(np.sin(w)+.5*np.sin(2*w)*np.exp(-t*3)+.22*np.sin(3*w)*np.exp(-t*6)))*env(t,d,.005,.05)*np.exp(-t*2.2)
def blok(n=84):t=T(.09);w=2*np.pi*f(n)*t;return (np.sin(w)+.5*np.sin(1.51*w)+.3*np.sin(2.7*w))*np.exp(-t*62)+.25*bp(noise(len(t)),1500,6000)*np.exp(-t*160)
def shk(d=.08):t=T(d);return hp(noise(len(t)),6200)*np.sin(np.pi*t/d)**2
def clap():
    t=T(.24);x=np.zeros(len(t))
    for o in(0,.009,.019):i=int(o*SR);x[i:]+=noise(len(t)-i)*np.exp(-t[:len(t)-i]*(95 if o<.018 else 24))
    return bp(x,1000,6000)*.6
def tak(p=1.0,w=1.0): # lastik + çelik plaka
    t=T(.34);return (np.sin(2*np.pi*(118*p*t+70*(1-np.exp(-t*60))/60))*np.exp(-t*17)+.9*bp(noise(len(t)),700,3800)*np.exp(-t*75)+w*.45*sum(np.sin(2*np.pi*q*p*t)*np.exp(-t*g) for q,g in((740,30),(1310,42),(2160,60))))
def iron(n=57,d=1.1):t=T(d);return sum(np.sin(2*np.pi*f(n)*k*t+i)*np.exp(-t*(3.4+2.6*i))*a for i,(k,a) in enumerate(((1,1),(1.58,.8),(2.24,.7),(2.92,.55),(4.16,.4),(5.43,.3))))*.42+.35*hp(noise(len(t)),2200)*np.exp(-t*85)
def tone(a,b,d):t=T(d);return np.sin(2*np.pi*np.cumsum(a+(b-a)*t/d)/SR)*env(t,d,.03,.06)
def click(c=2300):t=T(.03);return (bp(noise(len(t)),1800,7000)+.7*np.sin(2*np.pi*c*t))*np.exp(-t*190)
def creak(d,a,b):t=T(d);k=t/d;w=np.cumsum(a+(b-a)*k+10*np.sin(2*np.pi*6*t))/SR;return bp(np.sign(np.sin(2*np.pi*w)),250,2400)*np.sin(np.pi*k)*.6
def ding(n=84):t=T(1.0);return sum(np.sin(2*np.pi*f(n)*k*t)*np.exp(-t*(4+3*i))/(1+i) for i,k in enumerate((1,2.0,3.01)))*.6
def motor(d,a,b,g0=0,g1=1):t=T(d);fr=np.cumsum(a+(b-a)*t/d)/SR;return lp(2*(fr%1)-1+.5*(2*((fr*1.51)%1)-1),900)*np.interp(t/d,[0,1],[g0,g1])*env(t,d,.05,.05)
def su(d):t=T(d);return bp(noise(len(t)),900,6500)*(.8+.2*np.sin(2*np.pi*13*t))*env(t,d,.2,.3)*.6
def nefes(d,up):t=T(d);k=t/d;n=noise(len(t));return (bp(n,350,1500)*(1-k if not up else k)+bp(n,900,3200)*(k if not up else 1-k)*.7)*np.sin(np.pi*k)**1.3
G=[(43,[67,71,74,77]),(41,[65,69,72,79]),(48,[67,72,76,79]),(43,[67,71,74,81])]
#      başla bitir davul bas kalimba pan
SEC=[(0,4,1,1,1,0),(4,8,.45,.6,.5,.6),(8,12,.85,.8,.7,.3),(12,16,.6,.8,1,1),(16,20,.8,1,.7,.4),(20,24,.55,.7,.4,.2),(24,28,.9,1,.45,.3),(28,32,.7,.9,.9,.8),(32,36,1,1,1,.4),(36,41,1.05,1,1,.6),(41,45,1.1,1,.6,.2),(45,48,.4,.6,.7,1)]
def lv(q):
    for a,b,*v in SEC:
        if a<=q<b-1e-9:return v
    return [1,1,1,0]
AR=[0,2,1,3,2,0,3,1,2,3,0,2,1,3,2,1]
for bar in range(12):
    root,ns=G[bar%4];t0=lambda i:b_(bar*4)+i*S
    for i in range(16):
        d,s,k,p=lv(bar*4+i/4)
        if i in(0,3,6,8,11,14):m.add('drm',t0(i),kick(50),(.8 if i in(0,8) else .4)*d)
        if i in(4,12):m.add('drm',t0(i),clap(),.42*d,.1)
        if i in(6,7,14):m.add('drm',t0(i),blok(79 if i%2 else 84),.20*d,(-.35,.35)[i%2])
        m.add('drm',t0(i)+(.012 if i%2 else 0),shk(.07 if i%4 else .1),(.17 if i%4==2 else .09)*d,.25)
        if i in(0,3,6,8,11,14):
            o=(0,0,12,0,7,10)[(0,3,6,8,11,14).index(i)];m.add('bas',t0(i),rub(root+o-(2 if i==6 else 0),root+o,S*(2.8 if i in(0,3,8,11) else 1.8)),.44*s)
        if (i%8) in(0,3,6) or i in(10,13,15):
            n=ns[AR[(i+bar*3)%16]]+(12 if i in(6,13) else 0);m.add('kal',t0(i),kal(n),.23*k*(1 if i%8==0 else .75),(-.4,.35,.1)[i%3])
    p=lv(bar*4)[3]
    for j,n in enumerate(ns[:3]):m.add('pan',t0(0)+j*.02,pan(n-12),.13*p,(-.4,0,.4)[j]);m.add('pan',t0(8)+j*.02,pan(n),.07*p,(.4,0,-.4)[j])
FX=lambda t,x,g,p=0,b='fx':m.add(b,t,x,g,p)
TT=[b_(n) for n in(0,4,8,12,16,20,24,28,32,36,41,45)]
# geçişler: dişler kapanır
for i,t in enumerate(TT):
    if i and i not in(1,7,10):FX(t-.02,whoosh(.32),.36);FX(t+.27,iron(66,.3),.20);FX(t+.275,click(),.3)
# 1
FX(0,motor(.55,150,90,1,0),.34,.4);FX(.14,tak(1.0),1.1,-.15,'big');FX(.312,tak(1.14),1.15,.2,'big');FX(.14,iron(55,.7),.22,0,'big')
FX(.4,motor(.6,100,150,.2,1),.24,.2);FX(.953,tak(.96),.85,-.15,'big');FX(1.125,tak(1.1),.9,.2,'big');FX(1.2,motor(.65,100,155,.2,1),.24,.2);FX(1.807,tak(1.04),.8,-.15,'big');FX(1.98,tak(1.18),.85,.2,'big')
# 2: yavaş tak ... tak, sonra hızlı
t=TT[1];FX(t,motor(1.4,70,82,.6,.8),.16);FX(t+.368,tak(.8),1.15,-.2,'big');FX(t+.368,iron(52,.9),.30,-.2,'big');FX(t+1.316,tak(.88),1.15,.2,'big');FX(t+1.316,iron(55,.9),.30,.2,'big');FX(t+1.36,motor(.6,90,190,.8,.2),.25,.5);FX(t+1.55,whoosh(.75),.35);FX(t+1.85,tak(1.08),.75,-.1,'big');FX(t+2.15,tak(1.2),.75,.15,'big')
# 3: damga, makaralar
t=TT[2];FX(t+.22,thud(),1.0);FX(t+.22,bp(noise(int(.05*SR)),800,4000),.3);FX(t+1.28,thud(),1.05);FX(t+1.32,ding(79),.30);FX(t+1.40,ding(86),.26)
for h in(.3,.9,1.6,2.1):FX(t+h,creak(.4,120,170),.13,.3)
# 4: güneş, uzama
t=TT[3];FX(t+.25,tone(262,784,1.5),.10);FX(t+.25,tone(330,988,1.5),.06);FX(t+.3,creak(1.4,70,150),.30);FX(t+1.75,iron(50,.9),.28);FX(t+1.75,ding(86),.22);FX(t+1.75,thud(),.5)
# 5: sayaç
t=TT[4];last=-1
for i in range(200):
    u=i/200*1.75;k=min(max((u-.35)/1.35,0),1);k=4*k**3 if k<.5 else 1-(-2*k+2)**3/2;v=int(k*20)
    if v!=last and v>0:FX(t+u,click(1500+60*v),.26,(-.3,.3)[v%2])
    last=v
FX(t+.35,creak(1.3,90,140),.22);FX(t+1.7,ding(84),.36);FX(t+1.78,ding(91),.26);FX(t+.45,pop(74),.35)
# 6: fren, patlama
t=TT[5];tt=T(.75);FX(t+.4,bp(np.sign(np.sin(2*np.pi*np.cumsum(1150-260*tt/.75+30*np.sin(2*np.pi*31*tt))/SR)),700,3600)*env(tt,.75,.04,.3),.10,.4);FX(t+.1,creak(.45,60,210),.45);FX(t+.52,boom(1.5,44),1.05,0,'big');FX(t+.52,bp(noise(int(.35*SR)),500,5000)*np.exp(-T(.35)*11),.75,0,'big');FX(t+.56,iron(47,1.2),.5,0,'big')
for i in range(16):FX(t+.95+i*.055+R.random()*.04,click(900+R.random()*900),.24*(1-i/18),R.random()*1.4-.7);FX(t+.95+i*.055,thud(),.10)
# 7: dönüş, tok tok tok
t=TT[6];FX(t,motor(1.05,46,60,.7,1),.38);FX(t,creak(1.0,80,120),.22)
for h,n in((1.05,50),(1.55,52),(2.0,47)):FX(t+h,iron(n,1.0),.62,0,'big');FX(t+h,thud(),.95,0,'big')
FX(t+1.25,horn(.28,(66,70)),.26,.6);FX(t+1.78,horn(.18,(64,68)),.24,.6)
# 8: su, buhar, klik
t=TT[7];FX(t,su(1.95),.46);FX(t+.3,hp(noise(int(1.4*SR)),4200)*env(T(1.4),1.4,.3,.7),.13,.3);FX(t+1.3,motor(.55,60,80,.5,.8),.3);FX(t+1.85,iron(64,.8),.62,0,'big');FX(t+1.85,thud(),.8);FX(t+1.92,ding(88),.30);FX(t+2.12,horn(.2,(67,71)),.22,.5)
# 9: lastik dişlerde
t=TT[8]
for i in range(17):FX(t+.95+i*.062,tak(1.5,.6),.20,(-.2,.2)[i%2])
FX(t+.15,lp(noise(int(2.2*SR)),500)*env(T(2.2),2.2,.3,.4),.35);tt=T(.7);FX(t+1.05,bp(noise(len(tt)),2500,8000)*np.sin(np.pi*tt/.7)**2,.30);FX(t+1.72,iron(69,.7),.40);FX(t+1.72,ding(81),.18)
# 10: 28 kiriş açılır
t=TT[9];last=-1
for i in range(260):
    u=i/260*2.2;k=min(max((u-.35)/1.75,0),1);k=4*k**3 if k<.5 else 1-(-2*k+2)**3/2;v=int(k*28)
    if v!=last and v>0:FX(t+u,iron(62+v*.5,.18),.17,(-.35,.35)[v%2]);FX(t+u,click(1200+50*v),.16)
    last=v
FX(t+2.1,ding(83),.34);FX(t+2.18,ding(90),.24);FX(t+2.1,thud(),.6)
# 11: hızlı kayma, kronometre
t=TT[10]
for i in range(9):FX(t+.05+i*.27,click(2700 if i%2 else 2300),.30)
for h in(.45,1.4):FX(t+h,whoosh(.72,h<1),.75);FX(t+h,creak(.7,90 if h<1 else 150,150 if h<1 else 90),.30);FX(t+h+.68,iron(52,.6),.38,0,'big');FX(t+h+.68,thud(),.6)
# 12: tak tak, nefes
t=TT[11];FX(t+.05,tak(1.0),.95,-.2,'big');FX(t+.22,tak(1.14),.95,.2,'big');FX(t+.05,nefes(.75,False),.85);FX(t+.8,nefes(.95,True),.85);FX(t+1.0,motor(.875,72,95,0,.25),.30,.2)
# telefon hoparlörü için denge
for k,g in(('bas',.62),('kal',2.5),('pan',2.0),('drm',.85),('big',.82)):m.b[k]*=g
for k in m.b:
    for ch in(0,1):x=m.b[k][:,ch];m.b[k][:,ch]=x-.5*lp(x,110)+.9*hp(x,1400)
m.out(sys.argv[1],send={'kal':.35,'pan':.5,'fx':.16,'big':.6},rev=.4,tail=1.4,drive=1.9,loop=True)
