"""Ozgun muzik ve efekt sentezi (numpy). Her video icin ayri tempo, ton ve ritim kullan."""
import numpy as np
from scipy.signal import fftconvolve,butter,sosfilt
from scipy.io import wavfile
SR=44100;R=np.random.default_rng(4)
def T(d):return np.arange(int(d*SR))/SR
def f(m):return 440*2**((m-69)/12)
def lp(x,c,o=2):return sosfilt(butter(o,min(c,SR*.45),'low',fs=SR,output='sos'),x)
def hp(x,c,o=2):return sosfilt(butter(o,c,'high',fs=SR,output='sos'),x)
def bp(x,a,b):return sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def noise(n):return R.standard_normal(n)
class Mix:
    def __init__(s,D):s.D=D;s.N=int(SR*D);s.b={}
    def add(s,b,t,x,g=1,pan=0):
        B=s.b.setdefault(b,np.zeros((s.N+SR*4,2),np.float32));i=int(t*SR)
        if i<0 or i>=s.N:return
        x=np.asarray(x,np.float32);e=min(len(x),len(B)-i);B[i:i+e,0]+=x[:e]*g*np.cos((pan+1)*np.pi/4)*1.414;B[i:i+e,1]+=x[:e]*g*np.sin((pan+1)*np.pi/4)*1.414
    def out(s,path,send=None,rev=.5,tail=2.0,drive=1.7,fadein=.02,fadeout=.3,loop=False):
        send=send or {}
        wet=sum(s.b[k]*g for k,g in send.items() if k in s.b);k=sum(s.b.values())
        if send:
            ir=np.stack([lp(noise(int(tail*SR))*np.exp(-T(tail)*6/tail),5200) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));k=k+rev*np.stack([fftconvolve(wet[:,c],ir[:,c])[:len(wet)] for c in(0,1)],1)
        if loop:k[:SR*4]+=k[s.N:s.N+SR*4]
        k=k[:s.N];k=np.stack([hp(k[:,c],32) for c in(0,1)],1);k=np.tanh(k/np.abs(k).max()*drive)*.9;tt=np.arange(s.N)/SR
        if not loop:k*=np.interp(tt,[0,fadein,s.D-fadeout,s.D],[0,1,1,0])[:,None]
        wavfile.write(path,SR,(k*32767).astype(np.int16))
def pad(ms,d,cut=1400,rel=1.2):
    t=T(d+rel);o=0
    for m in ms:
        for det in(-.06,.05):p=f(m+det)*t+R.random();o=o+(2*(p%1)-1)
    return lp(o,cut)*np.minimum(t/.5,1)*np.clip((d+rel-t)/rel,0,1)/len(ms)/2
def pluck(m,d=.9,br=3.0):t=T(d);w=2*np.pi*f(m)*t;return np.sin(w+br*np.exp(-t*9)*np.sin(2*w))*np.exp(-t*5.2)*np.minimum(t/.004,1)
def bass(m,d,gr=.35):t=T(d);w=2*np.pi*f(m)*t;return np.tanh(1.6*(np.sin(w)+gr*np.sin(2*w)+gr*.5*np.sin(3*w)))*np.minimum(t/.008,1)*np.clip((d-t)/.05,0,1)*np.exp(-t*.9)
def kick(b=48):t=T(.38);return np.sin(2*np.pi*(b*t+95*(1-np.exp(-t*34))/34))*np.exp(-t*9)
def hat(d=.06):t=T(d);return hp(noise(len(t)),7500)*np.exp(-t*60)
def snap():t=T(.22);return bp(noise(len(t)),1100,4200)*np.exp(-t*24)
def whoosh(d=.8,up=True):t=T(d);n=noise(len(t));k=t/d;a=lp(n,900);b=bp(n,900,5000);return(a*(1-k)+b*k if up else a*k+b*(1-k))*np.sin(np.pi*k)**2
def boom(d=1.6,fr=46):t=T(d);return np.sin(2*np.pi*(fr*t+60*(1-np.exp(-t*22))/22))*np.exp(-t*3.2)+.25*lp(noise(len(t)),500)*np.exp(-t*9)
def pop(m=84):t=T(.13);return np.sin(2*np.pi*f(m)*(t+2*t*t))*np.exp(-t*34)
def thud():t=T(.35);return np.sin(2*np.pi*(70*t+70*(1-np.exp(-t*40))/40))*np.exp(-t*13)+.3*lp(noise(len(t)),1200)*np.exp(-t*40)
def clank(m=74):t=T(.5);return sum(np.sin(2*np.pi*f(m)*r*t)*np.exp(-t*(9+4*i))/(1+i) for i,r in enumerate((1,2.76,5.4,8.9)))*.5+.3*hp(noise(len(t)),3000)*np.exp(-t*70)
def buzz(d=.45):t=T(d);return lp(np.sign(np.sin(2*np.pi*110*t))+np.sign(np.sin(2*np.pi*117*t)),1400)*.4*np.minimum(t/.01,1)*np.clip((d-t)/.05,0,1)
def horn(d=.9,ms=(63,67,70)):t=T(d);o=sum(2*((f(m)*t)%1)-1 for m in ms);return lp(o,2200)*np.minimum(t/.05,1)*np.clip((d-t)/.18,0,1)/3
