# Short 02 müziği: 112 bpm, re dorian, marimba + kaygan bas + "sıvı" efektleri, döngülü (14 ölçü = 30 sn)
import sys,os;sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ses import *
D=30.0;m=Mix(D);B=D/56;S=B/4;b_=lambda n:n*B
def env(t,d,a=.004,r=.05):return np.minimum(t/a,1)*np.clip((d-t)/r,0,1)
def mar(n,d=.5):t=T(d);w=2*np.pi*f(n)*t;return (np.sin(w)*np.exp(-t*7)+.35*np.sin(3.93*w)*np.exp(-t*22)+.12*np.sin(9.2*w)*np.exp(-t*50))*np.minimum(t/.002,1)
def slide(a,b,d):t=T(d);fr=f(a)+(f(b)-f(a))*np.minimum(t/.09,1);w=2*np.pi*np.cumsum(fr)/SR;return np.tanh(1.8*(np.sin(w)+.45*np.sin(2*w)+.18*np.sin(3*w)))*env(t,d,.006,.04)*np.exp(-t*1.4)
def clap():
    t=T(.25);x=np.zeros(len(t))
    for o in(0,.011,.022):i=int(o*SR);x[i:]+=(noise(len(t)-i)*np.exp(-t[:len(t)-i]*(90 if o<.02 else 20)))
    return bp(x,900,5200)*.6
def shk(d=.07):t=T(d);return hp(noise(len(t)),6000)*np.sin(np.pi*t/d)**2
def bub(n=70,d=.11):t=T(d);fr=f(n)*(1+1.5*(t/d)**2);return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.sin(np.pi*t/d)**1.5
def pour(d):
    t=T(d);x=bp(noise(len(t)),350,1500)*.35*np.minimum(t/.12,1)*np.clip((d-t)/.2,0,1)
    for k in range(int(d*17)):
        z=bub(58+int(R.integers(0,22))+int(10*k/(d*17)),.05+.06*R.random());i=int(R.random()*(len(t)-len(z)));x[i:i+len(z)]+=z*.5
    return x
def creak(d=.9,a=90,b=170):t=T(d);k=t/d;fr=a+(b-a)*k+14*np.sin(2*np.pi*7*t);w=np.cumsum(fr)/SR;return bp(np.sign(np.sin(2*np.pi*w))*(.5+.5*np.sign(np.sin(2*np.pi*31*t))),200,1900)*np.sin(np.pi*k)
def tone(a,b,d):t=T(d);return np.sin(2*np.pi*np.cumsum(a+(b-a)*t/d)/SR)*env(t,d,.03,.08)
CH=[(38,[62,65,69,72]),(38,[62,65,69,76]),(41,[60,65,69,72]),(43,[59,62,67,71])]
SEC=[(0,5,1,1,1),(5,10,1,1,.4),(10,13,.35,.6,0),(13,16,.6,.8,.5),(16,21,.8,.8,.8),(21,26,.55,.5,0),(26,32,1,1,1),(32,37,1,1,.8),(37,43,.65,.9,1),(43,53,1,1,1),(53,56,.8,1,.6)]
def lv(q):
    for a,b,d,s,l in SEC:
        if a<=q<b:return d,s,l
    return 1,1,1
MEL=[0,None,2,None,3,2,None,1,None,0,2,None,3,None,2,1]
for bar in range(14):
    root,ns=CH[bar%4]
    for i in range(16):
        q=bar*4+i/4;t=b_(q)+(S*.16 if i%2 else 0);d,bs,l=lv(q)
        if i in(0,6,10):m.add('drm',t,kick(46),.62*d*(1 if i!=6 else .7))
        if i in(4,12):m.add('drm',t,clap(),.52*d)
        m.add('drm',t,shk(.05 if i%2 else .07),(.26 if i%4==2 else .15)*d,(.35 if i%2 else -.35))
        if i in(0,3,6,10,13):m.add('bas',t,slide(root+(12 if i==6 else -2 if i==13 else 0)-(0 if i else 3),root+(12 if i==6 else 0),S*(2.6 if i in(0,10) else 1.6)),.31*bs)
        k=MEL[(i+bar*5)%16]
        if l and k is not None:m.add('mar',t,mar(ns[k]+(12 if (bar+i)%3 else 0)),.32*l,(-.45 if i%4<2 else .45))
    m.add('pad',b_(bar*4),pad([n for n in ns[:3]],B*4,1100 if lv(bar*4)[2]>.3 else 500,.5),.26)
FX=lambda t,x,g,p=0:m.add('fx',t,x,g,p)
for i in range(5,11):
    t=-1.42+i*.3;FX(t,whoosh(.32,False),.30,.4);FX(t,clank(80+i%3*2),.16);FX(t+.1,bub(66+i,.1),.35,-.2)
FX(0,boom(1.2,50),.5);FX(.02,pour(1.6),.35)
T1,T2,T2b,T3,T4,T5,T6,T7,T8,T8b,T9=[b_(n) for n in(5,10,13,16,21,26,32,37,43,48,53)]
for x in(T1,T3,T6,T8):FX(x-.12,whoosh(.42),.42)
for x in(T2,T4,T5,T7,T9):FX(x-.08,whoosh(.4,False),.34);FX(x,pour(.4),.30)
for i in range(8):t=T1+.28+i*.185;FX(t,thud(),.42);FX(t,mar(62+[0,2,3,5,7,9,10,12][i],.4),.36,.3)
FX(T1+1.75,mar(81,.8),.4);FX(T1+1.78,mar(86,.8),.3)
for h in(.604,1.208):FX(T2+h,tone(210,420,.16),.26);FX(T2+h,thud(),.25)
FX(T2b+.12,thud(),.95);FX(T2b+.12,boom(1.2,44),.6);FX(T2b+.12,clap(),.5)
FX(T3+.3,whoosh(.9),.5);FX(T3+.35,tone(180,420,.55),.10);FX(T3+.9,mar(74,.5),.25)
FX(T4+.1,creak(1.1,70,150),.42);FX(T4+.8,boom(1.5,38),.75);FX(T4+1.35,creak(.8,120,165),.30)
FX(T5+.25,pour(1.15),.62);FX(T5+1.05,mar(76,.6),.3);FX(T5+1.55,thud(),.6);FX(T5+1.9,mar(81,.6),.28)
FX(T6+.35,tone(220,560,.7),.12,-.3);FX(T6+.35,tone(220,330,.7),.12,.3);FX(T6+1.12,mar(69,.5),.28);FX(T6+1.25,mar(74,.5),.28)
FX(T7+.02,pop(74),.3);FX(T7+.36,buzz(.24),.42);FX(T7+.62,whoosh(.4),.5);FX(T7+1,pour(1.05),.62);FX(T7+1.8,mar(81,.7),.32);FX(T7+1.92,mar(86,.7),.24)
FX(T8+.12,bub(72,.12),.55);FX(T8+.5,pour(1.8),.36);FX(T8b+.08,bub(76,.12),.55);FX(T8b+.33,bub(80,.12),.55);FX(T8b+.2,pour(1.4),.3);FX(T8b+.95,mar(81,.7),.34);FX(T8b+1.05,mar(84,.7),.28)
FX(T9+.35,whoosh(1.2),.6);FX(T9+.4,tone(160,640,1.15),.07)
m.out(sys.argv[1],send={'mar':.45,'pad':.3,'fx':.22},rev=.4,tail=1.2,drive=1.6,loop=True)
