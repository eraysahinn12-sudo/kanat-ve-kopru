# Short 01 muzigi: 124 bpm, mi minor, tren ritmi, dongulu
import sys;sys.path.insert(0,'.')
from ses import *
D=31.0;m=Mix(D);B=D/64;bar=B*4
CH=[(40,[59,64,67,71]),(36,[60,64,67,72]),(43,[59,62,67,71]),(38,[57,62,66,69])]
def on(t):
    if t<2.35:return 1,1,1
    if t<4.6:return 0,0,0
    if t<7.15:return .5,.8,0
    if t<16.35:return .9,1,.6
    if t<22.9:return .8,1,.9
    return 1,1,1
for b in range(16):
    t0=b*bar;root,ns=CH[b%4]
    for i in range(16):
        t=t0+i*B/4;d,bs,ar=on(t)
        if d:
            if i%4==0:m.add('drm',t,kick(),.66*d)
            if i in(4,12):m.add('drm',t,snap(),.30*d)
            # tren tikirtisi: tak-tak ... tak-tak
            if i%8 in(0,1,4,5):m.add('drm',t,bp(noise(int(.05*SR)),900,3200)*np.exp(-T(.05)*90),.34*d*(1 if i%2==0 else .7),(-.4 if i%8<4 else .4))
            m.add('drm',t,hat(.04),.07*d*(1.4 if i%4==2 else .7),.2)
        if bs and i%2==0:m.add('bass',t,bass(root+(12 if i%8==6 else 0),B*.46,.6),.40*bs)
        if ar and i%2==0:m.add('plk',t,pluck(ns[(i//2*3)%4]+12,.5,2.4),.20*ar,(-.5 if i%4 else .5))
    m.add('pad',t0,pad(ns,bar,1500 if t0>7 else 700,.5),.30)
FX=lambda t,x,g,p=0:m.add('fx',t,x,g,p)
FX(0,horn(.95),.42);FX(.55,pop(79),.3);FX(1.05,clank(62),.5);FX(1.95,whoosh(.5,False),.45);FX(2.38,boom(1.8,40),.95)
for k in range(5):FX(2.75+k*.36,pop(96 if k%2 else 91),.22)
FX(4.3,whoosh(.45),.5);FX(5.2,pop(84),.2);FX(6.05,buzz(.5),.55);FX(6.05,thud(),.6);FX(6.75,whoosh(.5),.45)
FX(7.15,pop(76),.25);FX(7.72,whoosh(.5),.4);FX(8.0,boom(1.2,52),.75);FX(8.02,clank(76),.45)
FX(9.75,whoosh(.35),.35);FX(10.5,clank(70),.6);FX(10.5,thud(),.45);FX(12.75,whoosh(.35),.35);FX(13.7,whoosh(.9),.45);FX(14.5,clank(66),.5);FX(14.95,pop(88),.25)
FX(16.15,whoosh(.35),.35);FX(16.6,pop(84),.25);t=T(1.7);FX(16.9,np.sin(2*np.pi*(320*t+150*t*t))*.5*np.clip((1.7-t)/.1,0,1)*np.minimum(t/.05,1),.10);FX(18.6,clank(79),.35)
FX(19.8,pop(79),.25);t=T(1.7);FX(20,np.sin(2*np.pi*(260*t+90*t*t))*.5*np.clip((1.7-t)/.1,0,1)*np.minimum(t/.05,1),.10);FX(21.8,pop(91),.28)
FX(22.4,whoosh(.7),.55);FX(22.95,boom(1.4,46),.8);FX(23.0,horn(.8,(67,71,74)),.36);FX(26.05,whoosh(.35),.35);FX(27.2,clank(81),.45);FX(28.95,whoosh(.45),.45)
m.out('/tmp/s01.wav',send={'plk':.5,'pad':.3,'fx':.25},rev=.45,tail=1.4,drive=1.05,loop=True)
