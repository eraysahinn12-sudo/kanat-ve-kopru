"""Uretim araci. Ornek:
  python3 yap.py kare s01 1080 1920 out.jpg 0 1.5 3        -> kontrol kareleri (tek sayfa)
  python3 yap.py js   s01 1080 1920 kapak.png "JS ifadesi"  -> tek gorsel
  python3 yap.py film s01 1080 1920 SURE cikti.mp4 ses.wav [crf]  -> videoyu cizer (2 parca paralel) ve sesi ekler
"""
import sys,os,io,base64,subprocess,multiprocessing as mp
from playwright.sync_api import sync_playwright
K=os.path.dirname(os.path.abspath(__file__))
def ac(p,s,w,h):
    b=p.chromium.launch(args=['--allow-file-access-from-files']);g=b.new_page()
    g.on('pageerror',lambda e:print('HATA',e,flush=True));g.goto(f'file://{K}/page.html?s={s}&w={w}&h={h}');g.wait_for_function('window.ok==1',timeout=60000);return b,g
def parca(a):
    s,w,h,f0,f1,out,crf=a
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-tune','animation','-crf',str(crf),'-g','60','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-video_track_timescale','15360',out],stdin=subprocess.PIPE)
    with sync_playwright() as p:
        b,g=ac(p,s,w,h)
        for f in range(f0,f1):ff.stdin.write(base64.b64decode(g.evaluate("t=>{draw(t);return cv.toDataURL('image/jpeg',.93)}",f/30)[23:]))
        b.close()
    ff.stdin.close();assert ff.wait()==0
def main():
    m,s,w,h=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
    if m=='kare':
        from PIL import Image
        out,ts=sys.argv[5],[float(x) for x in sys.argv[6:]];n=2 if w>h else 4;tw=960 if w>h else 480
        with sync_playwright() as p:
            b,g=ac(p,s,w,h);I=[Image.open(io.BytesIO(base64.b64decode(g.evaluate("t=>{draw(t);return cv.toDataURL('image/jpeg',.9)}",t)[23:]))).resize((tw,tw*h//w)) for t in ts];b.close()
        S=Image.new('RGB',(tw*n,(tw*h//w)*((len(I)+n-1)//n)))
        for i,x in enumerate(I):S.paste(x,((i%n)*tw,(i//n)*(tw*h//w)))
        S.save(out,quality=88)
    elif m=='js':
        with sync_playwright() as p:
            b,g=ac(p,s,w,h);d=g.evaluate("js=>{const r=eval(js);const k=(r&&r.toDataURL)?r:cv;return k.toDataURL('image/png')}",sys.argv[6]);b.close();open(sys.argv[5],'wb').write(base64.b64decode(d.split(',')[1]))
    else:
        dur,out,wav=float(sys.argv[5]),sys.argv[6],sys.argv[7];crf=int(sys.argv[8]) if len(sys.argv)>8 else 20
        N=round(dur*30);k=max(2,N//900+1);cut=[N*i//k for i in range(k+1)];os.makedirs('/tmp/seg',exist_ok=True)
        J=[(s,w,h,cut[i],cut[i+1],f'/tmp/seg/{s}_{i}.mp4',crf) for i in range(k)]
        with mp.Pool(2) as P:P.map(parca,J,chunksize=1)
        open('/tmp/seg/l.txt','w').write(''.join(f"file '{j[5]}'\n" for j in J))
        subprocess.check_call(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i','/tmp/seg/l.txt','-i',wav,'-map','0:v','-map','1:a','-c:v','copy','-af','lowpass=f=16500:p=2,lowpass=f=17000:p=2,aresample=192000,alimiter=limit=0.78:level=0:attack=1:release=50,aresample=48000','-c:a','aac','-b:a','320k','-movflags','+faststart','-shortest',out])
if __name__=='__main__':main()
