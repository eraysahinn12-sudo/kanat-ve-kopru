"""V02 müzik ve efektler: 72 vuruş, 3/4. Ölçü 2,5 sn; iki ölçü köprünün gerçek salınım süresi (5 sn). Açılış valsi fa majör, fırtına re minör, kapanış re majör."""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from ses import *
D=195.0;V=60/72;E=V/2;BR=V*3;m=Mix(D);q=np.random.default_rng(12)
# --- çalgılar
def yay(n,d,cut=1900,at=.02):# kısa yaylı
    t=T(d+.12);o=sum(2*((f(n+x)*t+q.random())%1)-1 for x in(-.05,.04,.0));return lp(o,cut)*np.minimum(t/at,1)*np.exp(-t*(2.2/d))*np.clip((d+.12-t)/.12,0,1)/3
def uzun(ns,d,cut=1500,at=.6):
    t=T(d+.8);o=0
    for n in ns:
        for x in(-.05,.05):vb=1+.0022*np.sin(2*np.pi*5.1*t+q.random()*6);o=o+2*((np.cumsum(f(n+x)*vb)/SR+q.random())%1)-1
    return lp(o,cut)*np.minimum(t/at,1)*np.clip((d+.8-t)/.8,0,1)/len(ns)/2
def klarnet(n,d,kay=0):
    t=T(d+.08);fr=f(n)*2**((kay*np.exp(-t*9))/12)*(1+.004*np.sin(2*np.pi*5.4*t)*np.clip(t*3-.4,0,1));p=2*np.pi*np.cumsum(fr)/SR;o=np.sin(p)+.42*np.sin(3*p)+.2*np.sin(5*p)+.09*np.sin(7*p)+.05*np.sin(2*p);return o*np.minimum(t/.03,1)*np.clip((d+.08-t)/.08,0,1)*(.85+.15*np.exp(-t*4))/1.6
def pizz(n,d=.5):t=T(d);w=2*np.pi*f(n)*t;return(np.sin(w)+.5*np.sin(2*w)*np.exp(-t*9)+.3*np.sin(3*w)*np.exp(-t*16))*np.exp(-t*8.5)*np.minimum(t/.003,1)
def marimba(n,d=.7):t=T(d);w=2*np.pi*f(n)*t;return(np.sin(w)+.35*np.sin(4*w)*np.exp(-t*22)+.12*np.sin(9.2*w)*np.exp(-t*50))*np.exp(-t*7)*np.minimum(t/.002,1)
def kutu(n,d=1.6):t=T(d);w=2*np.pi*f(n)*t;return(np.sin(w)+.5*np.sin(3*w)*np.exp(-t*5)+.3*np.sin(5.4*w)*np.exp(-t*12))*np.exp(-t*3.6)*np.minimum(t/.002,1)
def piyano(n,d=3.2):t=T(d);return sum(np.sin(2*np.pi*f(n)*h*(1+.0004*h*h)*t)*np.exp(-t*(1.1+.7*h))/h**1.25 for h in range(1,8))*np.minimum(t/.004,1)
def timp(n=38,d=1.5):t=T(d);w=2*np.pi*(f(n)*t+14*(1-np.exp(-t*30))/30);return(np.sin(w)+.45*np.sin(1.5*w)*np.exp(-t*5)+.3*np.sin(1.98*w)*np.exp(-t*7))*np.exp(-t*3.4)+.3*lp(noise(len(t)),1400)*np.exp(-t*45)
def tuba(n,d):t=T(d);w=2*np.pi*f(n)*t;return np.tanh(1.5*(np.sin(w)+.55*np.sin(2*w)+.35*np.sin(3*w)+.18*np.sin(4*w)))*np.minimum(t/.025,1)*np.clip((d-t)/.06,0,1)*np.exp(-t*1.1)
def firca(d=.12):t=T(d);return bp(noise(len(t)),3500,9500)*np.exp(-t*32)*np.minimum(t/.008,1)
# --- efektler
def ruz(d,s=0):# rüzgâr yatağı, 2,5 sn'de bir kabarır
    t=T(d);n=noise(len(t));a=bp(n,300,900);b=bp(n,900,2600);k=.5+.5*np.cos(2*np.pi*(t+s)/2.5);return a*(.6+.4*k)+b*.55*k**2
def inilti(n=45,d=1.7):# çelik iniltisi
    t=T(d);fr=f(n)*(1+.22*np.sin(np.pi*t/d)+.02*np.sin(2*np.pi*11*t));p=np.cumsum(fr)/SR;o=np.sign(np.sin(2*np.pi*p))*(.6+.4*np.sin(2*np.pi*31*t));return bp(o,260,1900)*np.sin(np.pi*t/d)**1.5
def citir(n=14,d=.7,s=.5):
    x=np.zeros(int((d+.2)*SR))
    for _ in range(n):
        i=int(q.random()**1.5*d*SR);u=T(.06);k=(bp(noise(len(u)),900,6500))*np.exp(-u*85);x[i:i+len(k)]+=k*(.4+q.random()*.8)
    return x
def suSes(d=2.6):t=T(d);n=noise(len(t));return(lp(n,900)*np.exp(-t*2.2)*1.3+bp(n,1200,6500)*np.exp(-t*1.7)*np.minimum(t/.05,1)*.8)
def kop_():t=T(.7);return clank(66)[:len(t)] if 0 else hp(noise(len(t)),1800)*np.exp(-t*42)+np.sin(2*np.pi*(900*np.exp(-t*7)+160)*t)*np.exp(-t*8)*.6
def kirbac(d=.5):t=T(d);return bp(noise(len(t)),1500,7000)*np.exp(-((t-.12)/.05)**2)
def ters(x):return x[::-1].copy()
def tik(g=0):t=T(.05);return np.sin(2*np.pi*(2300 if g else 1700)*t)*np.exp(-t*120)+.3*hp(noise(len(t)),5000)*np.exp(-t*260)
A=m.add
CH={'Dm':(38,[62,65,69]),'Bb':(34,[62,65,70]),'Gm':(43,[62,67,70]),'A':(33,[61,64,69]),'F':(41,[60,65,69]),'C':(36,[60,64,67]),'C7':(36,[58,64,67]),'Gm7':(43,[58,62,67]),'D':(38,[62,66,69]),'G':(43,[62,67,71]),'Bm':(35,[62,66,71]),'Am':(45,[60,64,69]),'Em':(40,[59,64,67])}
def ost(t0,t1,prog,g=1,oct=-12,tp=1,cut=1900):# yaylı ısrarı: sekizlik
    n=int(round((t1-t0)/E))
    for i in range(n):
        t=t0+i*E;ch=CH[prog[int((t-t0+1e-6)//BR)%len(prog)]];p=[ch[1][0],ch[1][2],ch[1][1],ch[1][2],ch[1][0]+12,ch[1][2]][i%6];A('yay',t,yay(p+oct,E*.8,cut),.30*g*(1.25 if i%6==0 else .8 if i%2 else 1),(-.3 if i%2 else .3))
        if i%6==0:A('yay',t,yay(ch[0]+12,E*1.6,1200),.34*g)
        if tp and i%6==0:A('tim',t,timp(ch[0]),.55*g)
        if tp>1 and i%6 in(3,5):A('tim',t,timp(ch[0]),.30*g)
def vals(t0,prog,g=1,fr=1):
    for b,cn in enumerate(prog):
        t=t0+b*BR;r,ns=CH[cn];A('bas',t,tuba(r+(12 if r<38 else 0),V*.85),.42*g)
        for k in(1,2):
            for j,n in enumerate(ns):A('piz',t+k*V+j*.008,pizz(n,.4),.17*g,(j-1)*.4)
            if fr:A('vur',t+k*V,firca(),.16*g,.2)
        if fr:A('vur',t,kick(55),.4*g)
# 1) KANCA 0-15
A('fx',0,ruz(15.2),.16);A('fx',0,timp(38),.9);A('fx',0,inilti(43,1.9),.17,-.2)
ost(0,10,['Dm','Dm','Bb','A'],1.0,-12,2);ost(10,14.17,['Gm','A'],1.1,-12,2,2400)
for t in(2.5,5,7.5,10):A('fx',t-.5,inilti(45 if t%5 else 42,1.8),.15,(-1)**int(t/2.5)*.3)
A('ped',2.5,uzun([50,57],7.3,900),.30);A('ped',10,uzun([55,58,61],4.4,1500),.34)
A('fx',2.42,whoosh(.5),.16);A('fx',6.5,boom(1.2,60),.45);A('fx',10.9,citir(26,.8),.55);A('fx',10.9,boom(1.6,50),.7)
t=T(3.7);A('fx',11.2,np.sin(2*np.pi*np.cumsum(880*np.exp(-t*.33))/SR)*np.minimum(t/.4,1)*np.clip((3.7-t)/.1,0,1)*.5,.12)
A('fx',14.3,whoosh(1.2),.34)
# 2) AÇILIŞ VALSİ 15-37.5
vals(15,['F','C7','F','Bb','F','C7','F','Gm7','F'],1.0)
MEL=[(0,72,1),(1,69,.5),(1.5,70,.5),(2,72,1),(3,74,1),(4,70,1),(5,67,1),(6,69,1),(7,72,.5),(7.5,74,.5),(8,77,1),(9,74,2),(11,72,1),
 (12,72,1),(13,69,1),(14,65,1),(15,67,.5),(15.5,69,.5),(16,70,1),(17,67,1),(18,69,1.5),(19.5,72,.5),(20,77,1),(21,79,1),(22,74,1),(23,70,1),(24,72,1),(25,69,1),(26,65,1)]
for b,n,d in MEL:
    dl=22.5<=15+b*V<33.4;A('mel',15+b*V,klarnet(n,d*V*.92,-2.5 if dl else 0),.23,.12)
    if b<9 or b>=18:A('mel2',15+b*V,klarnet(n-(3 if n in(72,77,69) else 4)-0,d*V*.9),.09,-.3)
A('fx',15,clank(79),.12);[A('fx',15.1+i*.21,pop(88+i%5),.05,q.random()-.5) for i in range(16)]
t=T(3.7);A('fx',15,bp(noise(len(t)),500,2600)*(.6+.4*np.sin(2*np.pi*2.2*t))*np.interp(t,[0,.3,3,3.7],[0,1,.8,0]),.05)# kalabalık
for i in range(6):# dalga kaymaları
    t0=22.5+i*2.5;t=T(1.5);k=np.sin(2*np.pi*np.cumsum(300+210*np.sin(np.pi*t/1.5*2))/SR)*np.sin(np.pi*t/1.5);A('fx',t0,k,.05,(-1)**i*.5)
A('fx',30.05,boom(.9,70),.4);A('fx',30.66,boom(.9,62),.4)
for i in range(4):A('fx',34+i*.8,horn(.22,(65,69)),.07,(-1)**i*.5)
# 3) HALATLAR 37.5-46.25
for i in range(12):A('piz',37.5+i*E,pizz([50,57,62][i%3]+0,.35),.22)
A('ped',37.5,uzun([50,57,61],2.4,1300),.26);t=T(2.0);A('fx',38.05,bp(np.sign(np.sin(2*np.pi*np.cumsum(140+70*t)/SR)),500,2400)*np.interp(t,[0,1.6,2],[0,1,.6]),.05)
for t0 in(40.05,40.65):A('fx',t0,kop_(),.5);A('fx',t0+.05,kirbac(),.6);A('fx',t0,boom(1,58),.4)
A('ped',42.5,uzun([53,58,62,67],3.4,1500,1),.36)
for i in range(9):A('fx',42.5+i*E,tik(i%2==0),.10)
A('fx',43,boom(1.4,55),.45)
# 4) MÜHENDİSLİK 46.25-66.25: marimba
PR=['Dm','C','Bb','C','Dm','F','Gm','A']
for b,cn in enumerate(PR):
    t0=46.25+b*BR;r,ns=CH[cn];A('bas',t0,tuba(r+(12 if r<38 else 0),V*1.3),.36);A('bas',t0+V*2,tuba(r+(12 if r<38 else 0)+7,V*.7),.26);A('ped',t0,uzun(ns,BR*.95,1100),.17)
    for i in range(6):
        n=(ns+[ns[0]+12])[[0,2,1,3,2,1][i]]+12;A('mar',t0+i*E,marimba(n),.24*(1 if i%2==0 else .75),(-.45 if i%2 else .45));A('mar',t0+i*E+E/2,marimba(n-12),.08,(.45 if i%2 else -.45))
        A('vur',t0+i*E,hat(),.07 if i%2 else .11,.25)
    A('vur',t0,kick(52),.5);A('vur',t0+V*1.5,kick(52),.3);A('vur',t0+V,snap(),.13);A('vur',t0+2*V,snap(),.13)
A('fx',46.6,pop(76),.2);A('fx',49.95,whoosh(.8,False),.22);A('fx',50.6,thud(),.6);A('fx',55.15,pop(86),.22);A('fx',58.8,pop(79),.15);A('fx',60.45,thud(),.5)
t=T(5.6);A('fx',60.5,bp(noise(len(t)),500,2400)*(.55+.45*np.sin(2*np.pi*1.6*t))*np.interp(t,[0,.5,5,5.6],[0,1,1,0]),.07)
for i,x in enumerate((54,55.25,56.5)):t=T(.5);A('fx',x,np.sin(2*np.pi*(180+60*np.sin(2*np.pi*7*t))*t)*np.exp(-t*6),.10)
A('fx',65.4,whoosh(1.1),.3)
# 5) SABAH 66.25-87.5
A('fx',66.25,ruz(29.2,1.25),.15)
for i in range(12):A('fx',66.25+i*E,tik(i%2==0),.13)
A('ped',66.25,uzun([50,53],4.8,700,1.2),.34);A('tim',66.25,timp(38),.5);A('tim',67.9,timp(38),.4)
t=T(2.5);A('fx',66.4,inilti(50,2.5),.13);A('fx',68.85,citir(18,.35),.6);A('fx',68.85,clank(62),.5);A('fx',68.88,boom(1.4,54),.7);A('fx',68.95,kirbac(),.4)
ost(71.25,75,['Dm','Dm'],.75,-12,1,1500);ost(75,85,['Dm','Bb','Gm','A'],1.1,-12,2,2400);ost(85,87.08,['A'],1.15,0,2,3000)
A('ped',75,uzun([62,65,69],4.9,1700),.24);A('ped',80,uzun([62,67,70],2.4,1800),.24);A('ped',82.5,uzun([61,64,69,73],4.6,2000,1.5),.28)
for i,t in enumerate(np.arange(72.5,87.5,2.5)):A('fx',t-.7,inilti([43,46,41,45,42,47][i],2.0),.12+.012*i,(-1)**i*.4)
A('fx',75.2,boom(1.2,56),.5);A('fx',78.75,tik(1),.15)
# 6) ÇÖKÜŞ 87.5-102.5
A('fx',87.5,timp(33,2.4),.9);A('ped',87.5,uzun([45,51],5.5,700,.3),.3)
for t0,h in((88.5,1),(90.0,.8),(91.6,.8)):A('fx',t0,citir(34,.9),.62*h);A('fx',t0,boom(1.8,46),.8*h);A('fx',t0+.1,clank(55),.4*h);A('fx',t0+.15,inilti(40,1.8),.2*h)
for t0,h in((92.13,1),(93.63,.85),(95.0,.55)):A('fx',t0,suSes(),.55*h);A('fx',t0,boom(2.4,40),.95*h)
for t0,n,g in((95.9,74,1),(96.9,69,.8),(97.7,65,.8),(98.75,70,.95),(99.6,69,.8),(100.4,62,.9),(101.4,61,.7)):A('piy',t0,piyano(n),.26*g,.1)
A('ped',95.5,uzun([50,57],3,650,1.5),.22);A('ped',98.75,uzun([46,53],3.2,650,1.2),.22);A('fx',95,ruz(7.6),.07)
# 7) GERİ SARMA ve SALINCAK 102.5-120
A('fx',102.55,ters(suSes(1.6)),.34);A('fx',103.3,ters(citir(30,1.2)),.4);t=T(2.9);A('fx',102.6,np.sin(2*np.pi*np.cumsum(260*np.exp(t*.62))/SR)*np.sin(np.pi*t/2.9)*(.6+.4*np.sign(np.sin(2*np.pi*17*t))),.07);A('fx',105.5,thud(),.7)
SW=[74,78,81,78,81,86,76,79,81,79,81,85,74,78,81,78,81,86,79,83,86,83,81,78]
for i in range(18):A('kut',106.25+i*E,kutu(SW[i]),.15*(1 if i%3==0 else .7),(-.35 if i%2 else .35))
for b,cn in enumerate(['D','A','D']):A('bas',106.25+b*BR,tuba(CH[cn][0]+(12 if CH[cn][0]<38 else 0),V*1.5),.3);A('ped',106.25+b*BR,uzun(CH[cn][1],BR*.95,1100),.15)
for t0 in(107.5,110,112.5):A('fx',t0-.18,whoosh(.4),.2);A('fx',t0,thud(),.45);A('fx',t0+.05,whoosh(1.1,False),.09)
A('fx',113.75,ruz(6.3),.14);ost(113.75,117.08,['Bb','A'],.7,-12,1,1700);A('ped',113.75,uzun([58,62,65],3.4,1400),.24);A('ped',116.25,uzun([57,61,64],1.2,1500,.3),.2)
A('fx',117.5,boom(2.4,48),1.0);A('fx',117.5,timp(38,2.2),.8);A('ped',117.5,uzun([50,57,62],2.4,900,.05),.32)
# 8) ÇIRPINMA 120-145: katman katman yükselir
P8=['Dm','Dm','Bb','Bb','Gm','A','Dm','Bb','Gm','A']
for b,cn in enumerate(P8):
    t0=120+b*BR;r,ns=CH[cn];k=b/9;A('bas',t0,tuba(r+(12 if r<38 else 0),V*2.4),.34+.1*k);A('ped',t0,uzun(ns,BR*.95,900+1100*k),.17+.09*k)
    for i in range(6):
        n=(ns+[ns[0]+12])[[0,1,2,3,2,1][i]];A('mar',t0+i*E,marimba(n+12),.17+.05*k,(-.4 if i%2 else .4))
        if b>=3:A('yay',t0+i*E,yay(n-12,E*.7,1400+900*k),.14+.10*k,(.3 if i%2 else -.3))
        if b>=2:A('vur',t0+i*E,hat(),.05+.05*k,.25)
    A('vur',t0,kick(50),.35+.2*k)
    if b>=4:A('tim',t0,timp(r),.25+.3*k)
    if b>=6:A('vur',t0+V,snap(),.16);A('vur',t0+2*V,snap(),.16)
def vor(d=1.3,yon=1):t=T(d);n=noise(len(t));return bp(n,350,2200)*(.5+.5*np.sin(2*np.pi*(3+5*t/d)*t))*np.sin(np.pi*t/d)**1.3
for t0,g in((121,1),(131.4,1)):A('fx',t0,vor(1.8),.26*g)
for i in range(8):A('fx',135+i*1.25,vor(1.1),.12+.012*i,(-1)**i*.5)
for t0 in(123.9,131.7):A('fx',t0,whoosh(.7),.18)
A('fx',127.6,inilti(48,1.6),.1);A('fx',140.1,boom(1.9,52),.85);A('fx',140.1,timp(38,2),.6);A('fx',139.2,whoosh(1.0),.26)
# 9) VANTİLATÖR 145-150
t=T(5.1);A('fx',145,(bp(noise(len(t)),250,1300)+.35*np.sin(2*np.pi*np.minimum(118,60+60*t)*t))*np.interp(t,[0,1.1,4.6,5.1],[0,1,1,0]),.075)
A('fx',146,lp(noise(int(3.8*SR)),3500)*np.clip(np.sin(2*np.pi*4.8*T(3.8)),0,1)**3*np.interp(T(3.8),[0,.4,3.3,3.8],[0,1,1,0]),.07)
for i in range(12):A('mar',145+i*E,marimba([74,69,65,69,74,77,76,72,67,72,76,79][i]),.17,(-.4 if i%2 else .4))
for b,cn in enumerate(['Dm','C']):A('bas',145+b*BR,tuba(CH[cn][0]+(12 if CH[cn][0]<38 else 0),V*1.5),.32)
# 10) ÇÖZÜM 150-173.75: re majör
P10=['D','A','Bm','G','D','A','G','A','D','G']
for b,cn in enumerate(P10[:9]):
    t0=150+b*BR;r,ns=CH[cn];A('bas',t0,tuba(r+(12 if r<38 else 0),V*1.3),.4);A('bas',t0+2*V,tuba(r+(12 if r<38 else 0)+(7 if b%2 else 0),V*.8),.3);A('ped',t0,uzun(ns,BR*.95,1700),.24)
    for i in range(6):A('piz',t0+i*E,pizz((ns+[ns[0]+12])[[0,2,3,2,1,2][i]]+12,.45),.18,(-.4 if i%2 else .4));A('vur',t0+i*E,hat(),.09 if i%2 else .13,.25)
    A('vur',t0,kick(52),.55);A('vur',t0+V*1.5,kick(52),.34);A('vur',t0+V,snap(),.17);A('vur',t0+2*V,snap(),.17)
M2=[(0,78,1),(1,81,1),(2,83,1),(3,81,2),(5,76,1),(6,78,1),(7,74,1),(8,78,1),(9,79,1.5),(10.5,78,.5),(11,74,1),(12,78,1),(13,81,1),(14,86,1),(15,85,1),(16,81,1),(17,76,1),(18,79,1),(19,83,1),(20,79,1),(21,81,2),(23,85,1),(24,86,2.6)]
for b,n,d in M2:A('mel',150+b*V,klarnet(n-12,d*V*.93),.21,.1);A('mel2',150+b*V,uzun([n-12],d*V*.8,2400,.05),.10,-.25)
A('fx',154.1,pop(79),.18);A('fx',157.4,whoosh(.9),.2);[A('fx',157.9+i*.31,whoosh(.45),.06,q.random()-.5) for i in range(10)]
t=T(5);A('fx',161.25,bp(noise(len(t)),300,1500)*np.interp(t,[0,.6,4.4,5],[0,1,1,0]),.08)
A('fx',167,pop(83),.2);A('fx',170,ruz(3.8),.2);A('fx',170.2,boom(1.4,58),.6)
# 11) KAPANIŞ 173.75-195
A('ped',173.75,uzun([55,62,67],3.6,900,.8),.26);[A('piy',173.75+i*V*1.5,piyano(n),.24) for i,n in enumerate((74,71,67))]
A('ped',177.5,uzun([57,62,66,74],4.9,2200,1.2),.4)
for b,cn in enumerate(['D','A']):
    t0=177.5+b*BR;r,ns=CH[cn];A('bas',t0,tuba(r+(12 if r<38 else 0),V*2.6),.4);A('tim',t0,timp(r),.4)
    for i in range(6):A('piz',t0+i*E,pizz((ns+[ns[0]+12])[[0,1,2,3,2,1][i]]+12,.5),.2,(-.4 if i%2 else .4))
for b,n,d in((0,81,1),(1,83,1),(2,86,1),(3,85,2),(5,81,1)):A('mel',177.5+b*V,klarnet(n-12,d*V*.94),.2,.1)
vals(182.5,['D','G','D','A','D'],.85,1);A('fx',182.5,timp(38,2),.6)
for b,n,d in((0,78,1),(1,74,1),(2,69,1),(3,71,1),(4,74,1),(5,79,1),(6,78,2),(8,74,1),(9,76,1),(10,73,1),(11,69,1),(12,74,2.5)):A('kut',182.5+b*V,kutu(n,1.6),.19,.1);A('mel',182.5+b*V,klarnet(n-12,d*V*.9),.1,-.1)
A('fx',182.9,pop(79),.15);A('fx',183,pop(84),.12);A('fx',184,pop(88),.15)
# telefonda duyulsun: bas az, orta-tiz dolgun
for k,g in dict(bas=.86,tim=.8,ped=1.0,yay=1.15,mar=1.15,mel=1.1).items():
    if k in m.b:m.b[k]*=g
m.out(sys.argv[1] if len(sys.argv)>1 else 'music.wav',send=dict(yay=.3,piz=.4,mel=.4,mel2=.5,mar=.4,kut=.6,piy=.7,ped=.25,tim=.3,vur=.08,fx=.25),rev=.5,tail=2.2,drive=2.1,fadein=.01,fadeout=1.2)
# --- bölüm dengesi: 3 sn'lik ortalamaya göre yarı oranında eşitle, sonra yumuşak sınırla
P=sys.argv[1] if len(sys.argv)>1 else 'music.wav';_,x=wavfile.read(P);x=x/32768.;x=np.stack([hp(c-.55*lp(c,70,1),38)+.62*hp(lp(c,7500,1),1300,1) for c in x.T],1);h=int(.05*SR);e=np.array([(x[i:i+h]**2).mean() for i in range(0,len(x),h)]);w=np.hanning(61);w/=w.sum();r=np.sqrt(np.convolve(e,w,'same'))+1e-4;ref=np.median(r)
g=np.clip((ref/r)**.42,.75,1.7);g=np.convolve(np.pad(g,20,'edge'),np.ones(41)/41,'valid');g=np.interp(np.arange(len(x)),np.arange(len(g))*h+h/2,g);x=x*g[:,None]*1.66;x=np.tanh(x*.95)/.95*.86
x*=np.interp(np.arange(len(x))/SR,[0,.01,D-1.2,D],[0,1,1,0])[:,None];wavfile.write(P,SR,(np.clip(x,-1,1)*32767).astype(np.int16))
